"""Run every ```sql example query on the example data.

``test_sql_blocks.py`` checks that each query parses and names real columns.
This file runs the queries. It loads the CSV files in ``specification/data``
into one table per dataset. Each ```sql block in ``supported_features`` must
then

* run without an error, and
* return at least one row, and
* have a value in every column that it computes, in at least one row.

A query that the example data cannot answer yet is listed in ``KNOWN`` with the
reason. The test fails when the result of a listed query changes, so an entry
is removed as soon as the data or the query is fixed. A listed query has little
protection until then: a second fault that also gives no rows is not seen. The
test does not say if the numbers in a result are right.

A second test reads the queries without running them. Many IDs are unique only
within an owner: one service provider, one invoice issuer, or one invoice. A
query that groups, joins, or filters by such an ID must do the same with the
column that names the owner. Otherwise it can add up the rows of two owners
that use the same ID. The test does not look at window functions, HAVING,
COUNT(DISTINCT), GROUP BY ALL, ROLLUP, CUBE, GROUPING SETS, a filter other than
``=``, a filter on an ID inside JSON, or a renamed ID. It takes two steps that
are each limited to one owner as the same owner. It does not see that a step
drops an owner that an earlier step shows, also with ``*``.

Values for ``?``: a time range covers all example data. Queries with other
inputs have their values in ``INPUTS``.

Queries run in DuckDB. sqlglot translates them from BigQuery, which several
pages name as the dialect of their JSON functions.
"""

import csv
import re
from datetime import datetime
from pathlib import Path

import duckdb
import pytest
import sqlglot
from sqlglot import exp

from test_sql_blocks import _SQL_BLOCK_RE, DATASETS_DIR, SPEC_DIR

DATA_DIR = SPEC_DIR / "data"
FEATURES_DIR = SPEC_DIR / "supported_features"

TABLES = {
    "billing_period": "BillingPeriod",
    "contract_commitment": "ContractCommitment",
    "cost_and_usage": "CostAndUsage",
    "invoice_detail": "InvoiceDetail",
    "sku_price": "SkuPrice",
}
# The dataset of the files in each folder of specification/data.
FOLDERS = {
    "ai_model_billing": "CostAndUsage",
    "ai_model_identity": "CostAndUsage",
    "ai_prompt_caching": "CostAndUsage",
    "commitment_discount_flexibility": "CostAndUsage",
    "commitment_discount_scenarios": "CostAndUsage",
    "commitment_eligibility": "CostAndUsage",
    "contract_commitments": "ContractCommitment",
    "correction-handling-examples": "CostAndUsage",
    "invoice_detail": "InvoiceDetail",
    "saas_examples": "CostAndUsage",
    "sku_price_examples": "SkuPrice",
}
# Columns of earlier releases that some example files still have.
OLD_COLUMNS = {"ProviderName", "PublisherName"}
TYPES = {"Decimal": "DECIMAL(38, 12)", "Date/Time": "TIMESTAMP"}

RANGE_START = datetime(2000, 1, 1)
RANGE_END = datetime(2100, 1, 1)

TODAY = datetime(2026, 3, 1)
CONTRACT = "auraweb:contract::ACCT-123456789012:agreements/ctr-7f3a91b2c4d5"
STORAGE = "AURAWEB-STORAGE-OBJECT-STD"

# Values for the queries that take more than a time range, by page and heading.
INPUTS = {
    ("catalog_discovery_and_price_estimation", "Find the List Prices in Force at a Point in Time"): ["Aura Web", "Aura Web Compute", TODAY, TODAY],
    ("catalog_discovery_and_price_estimation", "Estimate the Cost of a Planned Workload"): ["Aura Web", "AURAWEB-USEAST1-COMPUTE-ONDEMAND-STANDARD", 730, TODAY],
    ("catalog_discovery_and_price_estimation", "Identify the Prices a Billing Account is Eligible For"): ["Aura Web", TODAY, TODAY, "ACCT-123456789012"],
    ("catalog_discovery_and_price_estimation", "Separate Usage Rates from Purchase Fees and Credit Values"): ["Aura Web", TODAY, TODAY],
    ("catalog_discovery_and_price_estimation", "Find Announced Price Changes and Scheduled Retirements"): ["Aura Web", TODAY, TODAY],
    ("catalog_discovery_and_price_estimation", "Compare List Prices Across Regions"): ["Aura Web", "Aura Web Compute", TODAY, TODAY],
    ("custom_columns", "Example SQL Query"): ["Virtual Warehouse Compute", RANGE_START, RANGE_END],
    ("data_generator_calculated_split_cost_allocation", "Find How a Single Resource Has Been Split"): ["any", RANGE_START, RANGE_END],
    ("invoice_reconciliation", "Reconcile Cost and Usage to Invoice Detail by Invoice ID"): ["INV-2025-001"],
    ("invoice_reconciliation", "Reconcile Cost and Usage to Invoice Detail by Invoice Detail ID"): ["Aura Web", "INV-2025-001"],
    ("invoice_reconciliation", "Reconcile Multi-Currency Settlement Using Lineage IDs"): ["AUIN25-1286479"],
    ("invoice_reconciliation", "Validate Tax Variance"): ["INV-2025-001"],
    ("rate_optimization_and_contract_evaluation", "Measure What Negotiation Reduces the Rate By"): ["Aura Web", "Aura Web Compute", CONTRACT, TODAY],
    ("rate_optimization_and_contract_evaluation", "Compare Public and Negotiated Prices at a Given Quantity"): ["Aura Web", STORAGE, "us-east-1", "GB-Months", "USD", 100000, TODAY, CONTRACT],
    ("rate_optimization_and_contract_evaluation", "Identify the Next Quantity Tier"): ["Aura Web", STORAGE, "Aura Web", "AURAWEB-COMPUTE-VM-STD-8X32", "Aura Web", "AURAWEB-ANALYTICS-SCAN", TODAY, TODAY],
    ("rate_optimization_and_contract_evaluation", "Evaluate the Purchase Terms Offered for a SKU"): ["Aura Web", "AURAWEB-COMMITMENT-FLEXSPEND", TODAY, TODAY],
    ("rate_optimization_and_contract_evaluation", "Project the Effect of Moving Consumption to a Contracted Rate"): [RANGE_START, RANGE_END, "Aura Web", CONTRACT],
    ("rate_optimization_and_contract_evaluation", "Compare Recorded Unit Prices with Published Rates"): ["Aura Web", CONTRACT, RANGE_START, RANGE_END],
    ("service_provider_services", "Example SQL Query"): ["Virtual Warehouse Compute", RANGE_START, RANGE_END],
    ("verify_compare_track_unit_prices", "Example SQL Query"): ["AURAWEB-USEAST1-COMPUTE-ONDEMAND-STANDARD", RANGE_START, RANGE_END],
}
# Names that a page writes as text to replace.
NAMES = {"<Example SaaS Provider>": "Solora AI", "<Example CSP Marketplace>": "Aura Web"}

# Queries that the example data cannot answer yet: the result, or a part of the
# error message, and the reason.
NO_ROWS, NO_VALUE = "no rows", "no value"
SPLIT = "No example file has a charge with split cost allocation."
APPLIED = "No example file has a value in ContractApplied."
KNOWN = {
    ("commit_usage_and_under_usage", "Report on Unused Capacity Reservations"): (NO_ROWS, "No example file has a capacity reservation."),
    ("commitment_program_eligibility_details", "Identify Eligible Capacity Reservation Spend"): (NO_ROWS, "No example file has a charge that is eligible for either program type."),
    ("contract_commitments", "Report on Initial Contract Commitment"): (NO_ROWS, APPLIED),
    ("contract_commitments", "Report on Usage Against Contract Commitment"): (NO_ROWS, APPLIED),
    ("contract_commitments", "Report on Usage Against Contract Commitment by Category"): ('column "CA" must appear in the GROUP BY clause', "ContractCommitmentId in GROUP BY can be the alias or the column of ContractCommitment, and DuckDB takes the column (#2882)."),
    ("data_generator_calculated_split_cost_allocation", "Find Resources with a Shared Cost"): (NO_ROWS, SPLIT),
    ("data_generator_calculated_split_cost_allocation", "Get Total Effective Cost by Resource ID (Ignore Shared Cost)"): (NO_ROWS, SPLIT),
    ("data_generator_calculated_split_cost_allocation", "Get Total Effective Cost by Allocated Resource ID"): (NO_ROWS, SPLIT),
    ("data_generator_calculated_split_cost_allocation", "Get Total Effective Cost by Allocated Service Name"): (NO_ROWS, SPLIT),
    ("data_generator_calculated_split_cost_allocation", "Find Total Unallocated Split Costs by Resource ID"): (NO_ROWS, SPLIT),
    ("data_generator_calculated_split_cost_allocation", "Find How a Single Resource Has Been Split"): (NO_ROWS, SPLIT),
    ("data_generator_calculated_split_cost_allocation", "Extract JSON from Allocated Method Details"): ('syntax error at or near "COLUMNS"', "DuckDB has no JSON_TABLE."),
    ("invoice_reconciliation", "Reconcile Cost and Usage to Invoice Detail by Invoice ID"): (NO_VALUE, "No Cost and Usage example file has an invoice of the Invoice Detail files."),
    ("invoice_reconciliation", "Reconcile Cost and Usage to Invoice Detail by Invoice Detail ID"): (NO_VALUE, "No Cost and Usage example file has an InvoiceDetailId."),
    ("rate_optimization_and_contract_evaluation", "Resolve the Quantity Tier That Applies to Observed Consumption"): (NO_ROWS, "No Cost and Usage example file has usage of a SKU with quantity tiers."),
    ("rate_optimization_and_contract_evaluation", "Project the Effect of Moving Consumption to a Contracted Rate"): (NO_ROWS, "The example file with matching SKU Price IDs has ProviderName, not ServiceProviderName."),
    ("rate_optimization_and_contract_evaluation", "Compare Recorded Unit Prices with Published Rates"): (NO_VALUE, "The example file with matching SKU Price IDs has ProviderName, not ServiceProviderName."),
}

# The column that names the owner of an ID, from the requirements of the ID.
# AllocatedResourceId is left out: its rule is a SHOULD.
PROVIDER, ISSUER, INVOICE = "ServiceProviderName", "InvoiceIssuerName", "InvoiceId"
OWNERS = {
    "BillingAccountId": ISSUER,
    "CapacityReservationId": PROVIDER,
    "CommitmentDiscountId": PROVIDER,
    "ContractCommitmentId": PROVIDER,
    "ContractId": PROVIDER,
    "CredentialId": PROVIDER,
    "InvoiceDetailId": INVOICE,
    "InvoiceId": ISSUER,
    "PrincipalId": PROVIDER,
    "ResourceId": PROVIDER,
    "SkuId": PROVIDER,
    "SkuPriceId": PROVIDER,
}
# Queries that do not name the owner yet, and the IDs that lack it.
NO_OWNER = {
    ("account_structures", "Example SQL Query"): {"BillingAccountId"},
    ("billed_cost_and_invoice_alignment", "Example SQL Query"): {"InvoiceId"},
    ("charge_categorization", "Report on Commitment Discount Purchases"): {"BillingAccountId"},
    ("charge_categorization", "Report on Corrections"): {"BillingAccountId"},
    ("charge_categorization", "Report Recurring Charges"): {"CommitmentDiscountId"},
    ("commit_usage_and_under_usage", "Report on Unused Commitment Discounts"): {"BillingAccountId"},
    ("commit_usage_and_under_usage", "Report on Unused Capacity Reservations"): {"BillingAccountId"},
    ("contract_commitments", "Report on Usage Against Contract Commitment by Category"): {"ContractCommitmentId"},
    ("cost_comparison", "Discount Effectiveness by Service"): {"BillingAccountId"},
    ("data_generator_calculated_split_cost_allocation", "Find Resources with a Shared Cost"): {"ResourceId"},
    ("data_generator_calculated_split_cost_allocation", "Get Total Effective Cost by Resource ID (Ignore Shared Cost)"): {"ResourceId"},
    ("data_generator_calculated_split_cost_allocation", "Find Total Unallocated Split Costs by Resource ID"): {"ResourceId"},
    ("data_generator_calculated_split_cost_allocation", "Find How a Single Resource Has Been Split"): {"ResourceId"},
    ("data_granularity", "Example SQL Query"): {"BillingAccountId", "ResourceId", "SkuId"},
    ("invoice_reconciliation", "Reconcile Cost and Usage to Invoice Detail by Invoice ID"): {"InvoiceId"},
    ("invoice_reconciliation", "Reconcile Multi-Currency Settlement Using Lineage IDs"): {"InvoiceId"},
    ("invoice_reconciliation", "Validate Tax Variance"): {"InvoiceId"},
    ("marketplace_purchases", "Report Effective Cost by Resource for a CSP Marketplace"): {"ResourceId"},
    ("verify_compare_track_unit_prices", "Example SQL Query"): {"SkuId", "SkuPriceId"},
}


def _columns():
    """Return {table: {column ID: DuckDB type}} from the column files."""
    tables = {}
    for folder, table in TABLES.items():
        columns = tables[table] = {}
        for path in sorted((DATASETS_DIR / folder / "columns").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            name = re.search(r"^## Column ID\s+(\w+)", text, re.MULTILINE)
            kind = re.search(r"^\| Data type\s*\|\s*\[?([\w/]+)", text, re.MULTILINE)
            if name:
                columns[name[1]] = TYPES.get(kind[1] if kind else "", "VARCHAR")
    return tables


def _queries():
    """Return (page and line, heading, SQL) for every query of a feature."""
    found = []
    for page in sorted(FEATURES_DIR.glob("*.md")):
        text = page.read_text(encoding="utf-8")
        for block in _SQL_BLOCK_RE.finditer(text):
            before = text[: block.start()]
            heading = re.findall(r"^#+ (.+)$", before, re.MULTILINE)[-1].strip()
            line = before.count("\n") + 1
            found.append((f"{page.name}:{line}", (page.stem, heading), block[1]))
    return found


def _value(text, kind):
    """Return a CSV value as the column's type, or raise ValueError."""
    if text is None or text.strip().lower() in ("", "null"):
        return None
    if kind == "TIMESTAMP":
        return datetime.fromisoformat(text.strip().replace("Z", "+00:00")).replace(tzinfo=None)
    if kind.startswith("DECIMAL"):
        # Some SaaS example files write amounts as "$10,000.00".
        text = re.sub(r"[$,\s]", "", text)
        float(text)
        return text
    return text


def _load(con):
    """Load every example file, and return what could not be loaded."""
    problems = []
    tables = _columns()
    for table, columns in tables.items():
        con.execute(f"CREATE TABLE {table} ({', '.join(f'{c} {t}' for c, t in columns.items())}, x_CustomColumn VARCHAR)")
    for path in sorted(DATA_DIR.rglob("*.csv")):
        name = path.relative_to(DATA_DIR)
        table = FOLDERS.get(name.parts[0])
        if table is None:
            problems.append(f"{name}: add the folder to FOLDERS with its dataset")
            continue
        columns = {c.lower(): (c, kind) for c, kind in tables[table].items()}
        try:
            with path.open(encoding="utf-8-sig", newline="") as file:
                reader = csv.DictReader(file)
                headers = reader.fieldnames or []
                rows = [(reader.line_num, r) for r in reader if any(r.values())]
        except (UnicodeDecodeError, csv.Error) as exc:
            problems.append(f"{name}: {exc}")
            continue
        known, values = {}, []
        for header in headers:
            if header.lower() in columns:
                known[header] = columns[header.lower()]
            elif header not in OLD_COLUMNS and not header.startswith("x_"):
                problems.append(f"{name}: {header!r} is not a column of {table}")
        if not rows:
            problems.append(f"{name}: no rows")
        for line, row in rows:
            if None in row or None in row.values():
                problems.append(f"{name}, line {line}: more or fewer values than columns")
            values.append([])
            for header, (column, kind) in known.items():
                try:
                    values[-1].append(_value(row[header], kind))
                except ValueError:
                    values[-1].append(None)
                    problems.append(f"{name}, line {line}: {column} has {row[header]!r}, which is no {kind}")
        if rows and known:
            names, marks = ", ".join(c for c, _ in known.values()), ", ".join("?" * len(known))
            try:
                con.executemany(f"INSERT INTO {table} ({names}) VALUES ({marks})", values)
            except duckdb.Error as exc:
                problems.append(f"{name}: {str(exc).splitlines()[0]}")
    return problems


@pytest.fixture(scope="module")
def loaded():
    con = duckdb.connect()
    yield con, _load(con)
    con.close()


@pytest.fixture
def database(loaded):
    return loaded[0]


def test_example_files_load(loaded):
    """Every example file is in a known folder, with known columns and valid values."""
    if loaded[1]:
        pytest.fail("Example files that the tests cannot read in full:\n" + "\n".join(loaded[1]), pytrace=False)


def _dialect(sql):
    """BigQuery is named on the pages that read JSON with JSON_VALUE."""
    return "bigquery" if re.search(r"JSON_(VALUE|EXTRACT)", sql, re.IGNORECASE) else None


def _run(con, key, sql):
    """Run one example query and return (rows, column names, names of the columns that it copies)."""
    for text, name in NAMES.items():
        sql = sql.replace(text, name)
    trees = [tree for tree in sqlglot.parse(sql, read=_dialect(sql)) if tree]
    if len(trees) != 1:
        pytest.fail("Put each query in a block of its own", pytrace=False)
    copied = {e.alias_or_name for e in trees[0].selects if isinstance(e.unalias(), exp.Column)}
    query = trees[0].sql("duckdb", comments=False)
    count = query.count("?")
    ranged = count == 2 and re.search(r"PeriodStart >= \?\s+AND\s+[\w.]*Period(Start|End) <=? \?", query)
    if key not in INPUTS and count and not ranged:
        pytest.fail(f"Add the {count} values of this query to INPUTS as {key}", pytrace=False)
    values = INPUTS.get(key) or [RANGE_START, RANGE_END][:count]
    if len(values) != count:
        pytest.fail(f"The query takes {count} values, and INPUTS has {len(values)}. Change its entry {key}", pytrace=False)
    result = con.execute(query, values)
    return result.fetchall(), [c[0] for c in result.description], copied


QUERIES = _queries()
COLUMN_IDS = {name.lower() for columns in _columns().values() for name in columns}


def _check(con, key, sql):
    """Return (what is wrong or None, details)."""
    try:
        rows, names, copied = _run(con, key, sql)
    except (duckdb.Error, sqlglot.errors.SqlglotError) as exc:
        return str(exc).splitlines()[0], ""
    if not rows:
        return NO_ROWS, ""
    empty = [
        name
        for i, name in enumerate(names)
        if not (name in copied and name.lower() in COLUMN_IDS)
        and not name.lower().startswith("x_")
        and all(row[i] is None for row in rows)
    ]
    return (NO_VALUE, "in " + ", ".join(empty)) if empty else (None, "")


@pytest.mark.parametrize("key, sql", [pytest.param(k, s, id=i) for i, k, s in QUERIES])
def test_example_query_has_a_result(database, key, sql):
    """The query runs on the example data and gives a full result."""
    got, detail = _check(database, key, sql)
    expected, reason = KNOWN.get(key, (None, ""))
    if got == expected or (got and expected and expected in got):
        return
    if got is None:
        pytest.fail(f"This query has a result now. Remove it from KNOWN, where it says: {reason}", pytrace=False)
    if expected:
        advice = f"KNOWN expects {expected!r}: {reason} Change the entry if the new result is right."
    else:
        advice = "Fix the query, or add example data. If neither is possible yet, add the query to KNOWN with the reason."
    pytest.fail(f"The query gives {' '.join(filter(None, (got, detail)))} on the example data. {advice}\n\n{sql}", pytrace=False)


def _find(node, kind):
    """Nodes of one kind below a node, without those of a subquery."""
    walk = node.walk(prune=lambda n: isinstance(n, exp.Query)) if node else ()
    return [n for n in walk if isinstance(n, kind)]


def _parts(condition):
    """The parts of a condition that must all be true."""
    condition = condition.unnest()
    if isinstance(condition, exp.And):
        return _parts(condition.this) + _parts(condition.expression)
    return [condition]


def _keys(select):
    """Names and columns that a SELECT groups by or lists after DISTINCT."""
    keys = list(select.expressions) if select.args.get("distinct") else []
    aliases = {e.alias.lower(): e for e in select.expressions if e.alias}
    for key in select.args["group"].expressions if select.args.get("group") else []:
        if isinstance(key, exp.Literal) and key.is_int and int(key.name) <= len(select.expressions):
            key = select.expressions[int(key.name) - 1]
        elif isinstance(key, exp.Column) and not key.table:
            key = aliases.get(key.name.lower(), key)
        # An expression that is also in the SELECT list has the name it gets there.
        keys.append(next((e for e in select.expressions if e.unalias() == key), key))
    columns = [c for key in keys for c in _find(key, exp.Column)]
    return {key.alias_or_name.lower() for key in keys} | {c.name.lower() for c in columns}, columns


class _Sources:
    """The tables that a SELECT reads, and which of them share one owner."""

    def __init__(self, select, owner, ctes):
        self.parent = {}
        self.names = []
        first = select.args.get("from_")
        joins = select.args.get("joins") or []
        ctes = {**ctes, **{c.alias.lower(): c.this for c in select.ctes}}
        for source in ([first.this] if first else []) + [j.this for j in joins]:
            name = source.alias_or_name.lower()
            self.names.append(name)
            if isinstance(source, exp.Table):
                inner = {k: v for k, v in ctes.items() if k != source.name.lower()}
                query = ctes.get(source.name.lower())
            else:
                query, inner = source.this if isinstance(source, exp.Subquery) else None, ctes
                if query is None:  # UNNEST reads a value of another table.
                    for column in _find(source, exp.Column):
                        self.join(name, self.of(column))
            if query is not None and _one_owner(query, owner, inner):
                self.join(name, "one value")
        where = select.args.get("where")
        self.conditions = [c for c in [where and where.this] + [j.args.get("on") for j in joins] if c]
        for condition in self.conditions:
            for part in _parts(condition):
                if isinstance(part, exp.EQ):
                    left, right = part.this, part.expression
                    if self.is_column(right, owner):
                        left, right = right, left
                    if self.is_column(left, owner):
                        if isinstance(right, exp.Column):
                            self.join(self.of(left), self.of(right))
                        elif not _find(right, exp.Column):
                            self.join(self.of(left), "one value")
        self.using = [(j.this.alias_or_name.lower(), {c.name.lower() for c in j.args.get("using") or []}) for j in joins]
        for name, columns in self.using:
            if owner in columns:
                self.join(name, self.names[0])

    @staticmethod
    def is_column(node, name):
        return isinstance(node, exp.Column) and node.name.lower() == name

    def of(self, column):
        """The table of a column. A name without one is the alias of an UNNEST or the first table."""
        if column.table:
            return column.table.lower()
        return column.name.lower() if column.name.lower() in self.names else (self.names or [""])[0]

    def root(self, name):
        while self.parent.get(name, name) != name:
            name = self.parent[name]
        return name

    def join(self, a, b):
        self.parent[self.root(a)] = self.root(b)

    def same(self, names):
        return len({self.root(n) for n in names}) < 2

    def one_value(self, columns=()):
        """True if the tables of these columns, or else all tables, have one fixed owner."""
        # The table of a column without a table name is a guess, so all tables count then.
        tables = {self.of(c) for c in columns} if all(c.table for c in columns) else set()
        return self.same([*(tables or self.names), "one value"])


def _one_owner(query, owner, ctes):
    """True if all rows of a query come from one owner."""
    return isinstance(query, exp.Select) and _Sources(query, owner, ctes).one_value()


def _without_owner(sql):
    """Return the IDs that a query groups, joins, or filters by without their owner."""
    missing = set()
    for tree in filter(None, sqlglot.parse(sql, read=_dialect(sql))):
        ctes = {c.alias.lower(): c.this for c in tree.find_all(exp.CTE)}
        for select in tree.find_all(exp.Select):
            keys, key_columns = _keys(select)
            shown = {e.alias_or_name.lower() for e in select.expressions}
            shown |= {c.name.lower() for e in select.expressions for c in _find(e, exp.Column)}
            by_owner = {owner: _Sources(select, owner.lower(), ctes) for owner in set(OWNERS.values())}
            for name, owner in OWNERS.items():
                sources, low = by_owner[owner], name.lower()
                used = low in keys
                columns = [c for c in key_columns if c.name.lower() == low]
                for equal in (e for c in sources.conditions for e in _find(c, exp.EQ)):
                    sides = _find(equal, exp.Column)
                    if low not in {c.name.lower() for c in sides}:
                        continue
                    tables = {sources.of(c) for c in sides}
                    if len(tables) == 1:
                        used = True
                        columns += sides
                    elif not sources.same(tables):
                        missing.add(name)
                for table, using in sources.using:
                    if low in using and not sources.same([table, sources.names[0]]):
                        missing.add(name)
                named = owner.lower() in (keys or shown) or (not keys and select.is_star)
                if used and not named and not sources.one_value(columns):
                    missing.add(name)
    return missing


@pytest.mark.parametrize("key, sql", [pytest.param(k, s, id=i) for i, k, s in QUERIES])
def test_example_query_names_the_owner_of_an_id(key, sql):
    """An ID that is unique within its owner is not used without that owner."""
    missing, expected = _without_owner(sql), NO_OWNER.get(key, set())
    new, fixed = sorted(missing - expected), sorted(expected - missing)
    if new:
        add = ", ".join(f"{i} needs {OWNERS[i]}" for i in new)
        pytest.fail(f"The query groups, joins, or filters by an ID without its owner: {add}.\n\n{sql}", pytrace=False)
    if fixed:
        pytest.fail(f"The query names the owner now. Remove {', '.join(fixed)} from its entry in NO_OWNER.", pytrace=False)


def test_owners_hold_every_id_with_such_a_rule():
    """An ID that MUST be unique within something is in OWNERS with that owner."""
    owners = {"service provider": PROVIDER, "invoice issuer": ISSUER, "InvoiceId": INVOICE}
    rule = r"^\s*\* (\w+) MUST (?:be |be a |uniquely )(?:unique|identify)\b.*? within (?:the |a given |an? |)[\[*]*([^\]*.]+)"
    found = {
        (name, owners.get(owner.strip(), owner))
        for path in DATASETS_DIR.glob("*/columns/*.md")
        for name, owner in re.findall(rule, path.read_text(encoding="utf-8"), re.MULTILINE)
    }
    assert found
    wrong = sorted((name, owner) for name, owner in found if OWNERS.get(name) != owner)
    assert not wrong, f"OWNERS needs these IDs with the column that names their owner: {wrong}"


def test_lists_name_real_queries():
    """INPUTS, KNOWN, and NO_OWNER hold no query that was renamed or removed."""
    unknown = (set(INPUTS) | set(KNOWN) | set(NO_OWNER)) - {key for _, key, _ in QUERIES}
    assert not unknown, f"No page has these queries: {sorted(unknown)}"
