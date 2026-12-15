"""Tests for the checks in resolve_semantic.py. Run with: pytest specification/tools/semantic/tests"""

import contextlib
import io
import re
import sys
import tempfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from registry import Registry  # noqa: E402
from resolve_semantic import SemanticResolver  # noqa: E402

CU = "datasets/cost_and_usage"


def col(ident, display, dataset="CostAndUsage", folder=CU):
    return {"type": "col", "id": ident, "display": display, "dataset": dataset, "aliases": [],
            "anchor": f"datamodel.{dataset.lower()}.{ident.lower()}",
            "source": f"{folder}/columns/{ident.lower()}.md"}


ENTRIES = [
    {"type": "ds", "id": "CostAndUsage", "display": "Cost and Usage", "aliases": [],
     "anchor": "datamodel.costandusage", "source": f"{CU}/dataset.md"},
    col("BilledCost", "Billed Cost"),
    col("BilledCost", "Billed Cost", "InvoiceDetail", "datasets/invoice_detail"),
    col("ChargeCategory", "Charge Category"),
    col("ContractApplied", "Contract Applied"),
    col("Tags", "Tags"),
    {"type": "val", "id": "ChargeCategory.Usage", "column": "ChargeCategory", "value": "Usage",
     "dataset": "CostAndUsage", "display": '"Usage"', "aliases": [],
     "anchor": "datamodel.costandusage.chargecategory", "source": f"{CU}/columns/chargecategory.md"},
    {"type": "attr", "id": "JsonObjectFormat", "display": "JSON Object Format", "aliases": [],
     "anchor": "attributes.jsonobjectformat", "source": "attributes/json_object_format.md"},
    {"type": "omc", "id": "IncludesRegions", "display": "Includes Regions", "aliases": [],
     "anchor": "omc.includesregions", "source": "operating_model_conditions/includesregions.md"},
    {"type": "term", "id": "charge", "display": "Charge", "aliases": [],
     "anchor": "glossary:charge", "source": "glossary.md#glossary:charge"},
    {"type": "term", "id": "pascalcase", "display": "Pascal Case", "aliases": [],
     "anchor": "glossary:pascalcase", "source": "glossary.md#glossary:pascalcase"},
    {"type": "term", "id": "sku", "display": "SKU", "aliases": [],
     "anchor": "glossary:sku", "source": "glossary.md#glossary:sku"},
]


REVIEWED_COL = "---\nsemantic:\n  col: reviewed\n---\n\n"
# During the migration, only a file with "semantic:" front matter may hold tags (FOCUS022),
# so test files have it unless a test gives other front matter
TRACKED = "---\nsemantic:\n---\n\n"


def resolve(body, path="supported_features/sample.md", front=TRACKED):
    """Resolve body as the content of one source file; return (output, diagnostics).

    front is the file's front matter, which the build reads from the source file;
    markdown-pp's Include module drops it from the assembled text."""
    with tempfile.TemporaryDirectory() as spec_dir:
        source = Path(spec_dir) / path
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text(front + body + "\n", encoding="utf-8")
        resolver = SemanticResolver(Registry(ENTRIES), strict=False, spec_dir=Path(spec_dir))
        lines = [f"<!-- focus:begin {path} -->\n", *(f"{line}\n" for line in body.splitlines()),
                 f"<!-- focus:end {path} -->\n"]
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            out = resolver.run(lines)
    return "".join(out), err.getvalue()


def run(body, path="supported_features/sample.md", front=TRACKED, qualifiers=False):
    """Resolve body as the content of one source file; return the codes reported.

    The default file has no dataset, where every unqualified column tag gets FOCUS023.
    Most tests are about other checks, so FOCUS023 is left out unless qualifiers is True."""
    codes = re.findall(r"(?:INFO|WARN|ERROR) (FOCUS\d+)", resolve(body, path, front)[1])
    return codes if qualifiers else [c for c in codes if c != "FOCUS023"]


IN_CU = f"{CU}/columns/billedcost.md"


@pytest.mark.parametrize("body", [
    "[Charge Category](#col) and [ChargeCategory](#col)",
    "[JSON Object Format](#attr) and [JsonObjectFormat](#attr)",
    "[includes regions](#omc) and [Includes Regions](#omc)",
    "A [charge](#term), [charges](#term), a [Charge](#term) and [SKUs](#term).",
    "[Charges](#term) start this sentence. [Pascal case](#term) can too: [Pascal Case](#term).",
    "Each [Pascal Case](#term) ID.",
    "[charge category](#col:ChargeCategory) [ChargeCategory](#col) uses [\"Usage\"](#val:ChargeCategory).",
    "[Billed Costs](#col:CostAndUsage.BilledCost) and [CostAndUsage.BilledCost](#col:CostAndUsage.BilledCost)",
    "Tags are words; `ChargeCategory` is code; [ChargeCategory](#datamodel.chargecategory).",
])
def test_clean(body):
    assert run(body) == []


@pytest.mark.parametrize("body,code", [
    ("[charge category](#col)", "FOCUS012"),
    ("[Chargecategory](#col)", "FOCUS012"),
    ("[JSON object format](#attr)", "FOCUS012"),
    ("[cost and usage](#ds)", "FOCUS012"),
    ("Each [Pascal case](#term) ID.", "FOCUS013"),
    ("A [CHARGE](#term).", "FOCUS013"),
    ("A [Charge](#term) mid-sentence.", None),
    ("[ChargeCategory](#col) is [Usage](#val:ChargeCategory)", "FOCUS014"),
    ("Rows with [\"Usage\"](#val:ChargeCategory) only.", "FOCUS015"),
    ("[*charge*](#term)", "FOCUS016"),
    ("## About [ChargeCategory](#col)", "FOCUS017"),
    ("[ChargeCategory](#col:ChargeCategory)", "FOCUS018"),
    ("[Charge Category](#col:ChargeCategory)", "FOCUS018"),
    ("[ContractApplied](#col:CostAndUsage.ContractApplied)", None),
])
def test_reported(body, code):
    codes = run(body)
    # A capitalized term mid-sentence is the glossary's own form, so it is allowed
    assert codes == ([code] if code else [])


def test_qualifier_equal_to_file_dataset():
    assert run("[BilledCost](#col:CostAndUsage.BilledCost)", IN_CU) == ["FOCUS018"]
    assert run("[BilledCost](#col:InvoiceDetail.BilledCost)", IN_CU) == []


def test_value_in_its_own_column_file():
    assert run('Rows with ["Usage"](#val:ChargeCategory) only.', f"{CU}/columns/chargecategory.md") == []


def test_requirement_mixing_columnids_and_display_names():
    requirements = "## Requirements\n\n* [ChargeCategory](#col) MUST be null when [Billed Cost](#col) is 0.\n"
    # FOCUS003 reports the Display Name; FOCUS019 the mix within one requirement
    assert run(requirements, IN_CU) == ["FOCUS003", "FOCUS019"]


def test_requirement_is_a_statement_with_a_keyword():
    # A requirement uses entity IDs wherever it sits, with or without a Requirements heading
    assert run("* [Billed Cost](#col) MUST be a number.", IN_CU) == ["FOCUS003"]
    assert run("[BilledCost](#col) MUST be a number in [Cost and Usage](#ds).", IN_CU) == ["FOCUS003"]
    assert run("* [BilledCost](#col) MUST be a number in [CostAndUsage](#ds).", IN_CU) == []
    # Notes, "See" lines and quoted keywords under a Requirements heading are prose
    assert run("## Requirements\n\n> **Note:** [Billed Cost](#col) MUST is quoted elsewhere.\n", IN_CU) == []
    assert run("## Requirements\n\nSee [Billed Cost](#col) for details.\n", IN_CU) == []
    assert run('The keyword "MUST" in [Billed Cost](#col) and `MUST` in code.', IN_CU) == []


def test_untagged_columnid_exemptions():
    for body in ("## Column ID\n\nChargeCategory\n", "| ChargeCategory | text |\n",
                 '<a name="ChargeCategory"></a>\n', "```\nChargeCategory\n```\n"):
        assert run(body, front=REVIEWED_COL) == []


# Conversion status ("semantic:" front matter)

def test_untagged_text_passes_through_unchanged():
    body = "The ChargeCategory column links [Billed Cost](#datamodel.costandusage.billedcost) by hand.\n"
    out, err = resolve(body)
    assert out == body
    assert "FOCUS" not in err


def test_completeness_check_runs_only_for_reviewed_kinds():
    body = "The ChargeCategory column."
    assert run(body) == []
    assert run(body, front="---\nsemantic:\n  col: mechanical\n---\n\n") == []
    assert run(body, front="---\nsemantic:\n  term: reviewed\n---\n\n") == []
    assert run(body, front=REVIEWED_COL) == ["FOCUS004"]


def test_column_tags_in_a_file_with_no_dataset_name_their_dataset():
    """A column tag in a file with no dataset SHOULD include a Qualifier (FOCUS023)."""
    assert run("[ChargeCategory](#col) is set.", qualifiers=True) == ["FOCUS023"]
    assert run("[charge category](#col:ChargeCategory) is set.", qualifiers=True) == ["FOCUS023"]
    assert run("[ChargeCategory](#col:CostAndUsage.ChargeCategory) is set.", qualifiers=True) == []
    # A file with a dataset, from its location or its front matter, needs none
    assert run("[ChargeCategory](#col) is set.", path=IN_CU, qualifiers=True) == []
    assert run("[ChargeCategory](#col) is set.", front="---\ndataset: CostAndUsage\nsemantic:\n---\n\n",
               qualifiers=True) == []


def test_checks_on_present_tags_run_without_status():
    assert run("[charge category](#col)") == ["FOCUS012"]


def test_tags_need_semantic_front_matter():
    """During the migration, a file without "semantic:" front matter holds no tags (FOCUS022),
    reported once per file; text without tags needs no front matter."""
    assert run("[ChargeCategory](#col) and [charge](#term).", front="") == ["FOCUS022"]
    assert run("[ChargeCategory](#col).", front="---\naliases: [category]\n---\n\n") == ["FOCUS022"]
    assert run("ChargeCategory and [Charge Category](#datamodel.costandusage.chargecategory).", front="") == []
    assert run("[ChargeCategory](#col).", front="---\nsemantic:\n  term: mechanical\n---\n\n") == []


@pytest.mark.parametrize("front", [
    "---\nsemantic: [col, term]\n---\n\n",
    "---\nsemantic:\n  column: reviewed\n---\n\n",
    "---\nsemantic:\n  col: done\n---\n\n",
])
def test_invalid_conversion_status(front):
    assert run("Text.", front=front) == ["FOCUS020"]


def test_conversion_status_is_per_file():
    front = REVIEWED_COL
    with tempfile.TemporaryDirectory() as spec_dir:
        for path, text in (("a.md", front + "ChargeCategory\n"), ("b.md", "ChargeCategory\n")):
            (Path(spec_dir) / path).write_text(text, encoding="utf-8")
        resolver = SemanticResolver(Registry(ENTRIES), strict=False, spec_dir=Path(spec_dir))
        lines = ["<!-- focus:begin a.md -->\n", "ChargeCategory\n", "<!-- focus:end a.md -->\n",
                 "<!-- focus:begin b.md -->\n", "ChargeCategory\n", "<!-- focus:end b.md -->\n"]
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            resolver.run(lines)
    # Include drops the four front matter lines and the blank line after them; the line number
    # still counts them, so it matches the source file
    assert re.findall(r"^(\S+): ERROR (FOCUS\d+)", err.getvalue(), re.M) == [("a.md:6", "FOCUS004")]


# Linking, and the {.link} attribute that keeps a link wherever it is

def test_first_mention_links_and_later_mentions_do_not():
    out, err = resolve("[ChargeCategory](#col:CostAndUsage.ChargeCategory) and "
                       "[ChargeCategory](#col:CostAndUsage.ChargeCategory).")
    assert out == "[ChargeCategory](#datamodel.costandusage.chargecategory) and ChargeCategory.\n"


def test_link_attribute_links_a_later_mention():
    out, err = resolve("[ChargeCategory](#col) is set. [ChargeCategory](#col){.link} again.", path=IN_CU)
    link = "[ChargeCategory](#datamodel.costandusage.chargecategory)"
    assert out == f"{link} is set. {link} again.\n"
    assert "FOCUS" not in err


def test_link_attribute_counts_as_a_mention():
    out, _ = resolve("[charge](#term){.link}, then [charges](#term).")
    assert out == "[*charge*](#glossary:charge), then *charges*.\n"


def test_link_attribute_on_a_first_mention_is_reported():
    assert run("[ChargeCategory](#col){.link} is set.", path=IN_CU) == ["FOCUS024"]


def test_link_attribute_on_the_files_own_entity_links_and_is_reported():
    out, err = resolve("[BilledCost](#col){.link} is set.", path=IN_CU)
    assert out == "[BilledCost](#datamodel.costandusage.billedcost) is set.\n"
    assert re.findall(r"(?:INFO|WARN|ERROR) (FOCUS\d+)", err) == ["FOCUS025"]


@pytest.mark.parametrize("body", [
    "[ChargeCategory](#col){.links} is set.",
    "[ChargeCategory](#col){#anchor} is set.",
    "[ChargeCategory](#col) is [\"Usage\"](#val:ChargeCategory){.link}.",
])
def test_other_attributes_on_a_tag_are_errors(body):
    assert run(body, path=IN_CU) == ["FOCUS026"]


def test_attribute_after_a_hand_written_link_is_left_as_written():
    body = "[Billed Cost](#datamodel.costandusage.billedcost){.link} by hand.\n"
    out, err = resolve(body)
    assert out == body
    assert "FOCUS" not in err
