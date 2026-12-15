"""Reading the rules documents (conversion-rules.md, registry-rules.md) for their tests.

Each document has rule sections (level-3 headings) with a **Basis:** line that links
to the guideline sections the rule rests on, and fenced ```text blocks holding cases.
Its Guideline Sections table records a fingerprint of each cited guideline section,
so a test fails when a cited section changes.
"""

import hashlib
import html
import re
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
GUIDELINES_DIR = TOOLS.parents[2] / "guidelines" / "contributors"
GUIDELINES_LINK = "../../../guidelines/contributors/"
END_OF_RULES = "Guideline Sections"


def slug(heading):
    """GitHub's anchor for a heading."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def parse_rules(text, first_group):
    """Return {rule: {"basis": line, "blocks": [[line, ...], ...]}} for the level-3 sections
    from the level-2 heading first_group up to the Guideline Sections table. A block is a
    fenced ```text block whose first line names a field (e.g., "File:")."""
    rules, started, rule, fence, block = {}, False, None, None, []
    for line in text.splitlines():
        if fence:
            if line == fence:
                if rule and block and re.match(r"^\w+:", block[0]):
                    rules[rule]["blocks"].append(block)
                fence, block = None, []
            else:
                block.append(line)
            continue
        opening = re.match(r"^(`{3,})text$", line)
        if opening:
            fence = opening.group(1)
        elif line.startswith("## "):
            group = line[3:].strip()
            started = (started or group == first_group) and group != END_OF_RULES
            rule = None
        elif line.startswith("### "):
            rule = line[4:].strip() if started else None
            if rule:
                rules[rule] = {"basis": None, "blocks": []}
        elif rule and line.startswith("**Basis:**"):
            rules[rule]["basis"] = line
        elif rule and line.startswith("**Step:**"):
            rules[rule]["step"] = line[len("**Step:**"):].strip()
    return rules


def split_fields(lines, fields):
    """Split a case block into [(field, text)], in order. A field starts a line ("Field:"),
    and its text is the rest of that line or the lines that follow, up to the next field."""
    out, field, value = [], None, []
    pattern = re.compile(rf"^({'|'.join(fields)}):(?: (.*))?$")

    def finish():
        if field is not None:
            out.append((field, "\n".join(value) + "\n" if value else ""))

    for line in lines:
        match = pattern.match(line)
        if match:
            finish()
            field, value = match.group(1), [match.group(2)] if match.group(2) is not None else []
        else:
            value.append(line)
    finish()
    return out


# ---------------------------------------------------------------- basis and guideline sections

def basis_refs(line):
    """[(guideline file, "Heading > Item", href)] cited by a Basis line."""
    refs = []
    for text, href in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", line or ""):
        path, _, _ = href.partition("#")
        refs.append((path.rpartition("/")[2], text, href))
    return refs


def check_basis(rule, line):
    """Problems with a rule's Basis line, as a list of messages."""
    if not line:
        return [f"{rule}: no **Basis:** line"]
    refs = basis_refs(line)
    problems = [] if refs or "None" in line else [f"{rule}: the basis cites nothing and does not say None"]
    for file, ref, href in refs:
        expected = f"{GUIDELINES_LINK}{file}#{slug(ref.split(' > ')[0])}"
        if href != expected:
            problems.append(f"{rule}: {ref} links to {href}, expected {expected}")
    return problems


def guideline_section(text, ref):
    """The text of a heading's section, or of an item under it ("Heading > Label"). An item is
    a bold-labelled list item, a bold-labelled paragraph, or a row of an HTML table."""
    heading, _, label = ref.partition(" > ")
    lines = text.splitlines()
    # A line starting with # inside a code block (e.g., a comment) is not a heading
    in_code, headings = False, set()
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            in_code = not in_code
        elif not in_code and re.match(r"^#+ ", line):
            headings.add(i)
    start = next((i for i in sorted(headings) if lines[i].lstrip("#").strip() == heading), None)
    if start is None:
        return None
    level = len(lines[start]) - len(lines[start].lstrip("#"))
    end = next((i for i in sorted(headings) if i > start and re.match(r"^#{1,%d} " % level, lines[i])), len(lines))
    section = lines[start:end]
    if not label:
        return "\n".join(section)
    bold = rf"\*\*{re.escape(label)}(:\*\*|\*\*:?)"
    for i, line in enumerate(section):
        plain = html.unescape(re.sub(r"<[^>]+>", "", line)).strip()
        if re.match(rf"^(\* |\d+\. ){bold}", line):
            # A list item with its nested items and notes, up to the next unindented line
            stop = next((j for j in range(i + 1, len(section))
                         if section[j] and not section[j].startswith((" ", ">"))), len(section))
            return "\n".join(section[i:stop])
        if re.match(rf"^{bold}", line):
            # A labelled paragraph with what follows it, up to the next bold label or heading
            stop = next((j for j in range(i + 1, len(section))
                         if re.match(r"^(\*\*|#)", section[j])), len(section))
            return "\n".join(section[i:stop])
        if "<strong>" in line and re.match(rf"^{re.escape(label)}:?$", plain):
            # A row of an HTML table, from its <tr> to its </tr>
            first = max(j for j in range(i + 1) if "<tr>" in section[j])
            last = next(j for j in range(i, len(section)) if "</tr>" in section[j])
            return "\n".join(section[first:last + 1])
    return None


def fingerprint(section):
    return hashlib.sha256(" ".join(section.split()).encode("utf-8")).hexdigest()[:12]


def cited_sections(rules):
    """{(file, ref): [rule, ...]} in the order the rules cite them."""
    cited = {}
    for rule, data in rules.items():
        for file, ref, _ in basis_refs(data["basis"]):
            cited.setdefault((file, ref), []).append(rule)
    return cited


def recorded_sections(text):
    """{(file, ref): ([rule, ...], fingerprint)} from the Guideline Sections table."""
    table = text.split(f"## {END_OF_RULES}", 1)[1].split("\n## ", 1)[0]
    rows = {}
    for line in table.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and cells[3].startswith("`"):
            rows[(cells[0].strip("`"), cells[1])] = ([c.strip() for c in cells[2].split(";")], cells[3].strip("`"))
    return rows


def read_section(file, ref):
    path = GUIDELINES_DIR / file
    return guideline_section(path.read_text(encoding="utf-8"), ref) if path.exists() else None


def current_table(rules):
    rows = ["| Guideline | Section | Cited by | Fingerprint |", "| :--- | :--- | :--- | :--- |"]
    for (file, ref), citing in sorted(cited_sections(rules).items()):
        section = read_section(file, ref)
        rows.append(f"| `{file}` | {ref} | {'; '.join(citing)} | `{fingerprint(section) if section else 'missing'}` |")
    return "\n".join(rows)


def missing_sections(rules):
    return [f"{file}: {ref}" for file, ref in cited_sections(rules) if read_section(file, ref) is None]


def table_problems(rules, text):
    recorded, cited = recorded_sections(text), cited_sections(rules)
    problems = [f"cited but not in the Guideline Sections table: {f}: {r}" for f, r in cited if (f, r) not in recorded]
    problems += [f"in the Guideline Sections table but not cited: {f}: {r}" for f, r in recorded if (f, r) not in cited]
    problems += [f"{f}: {r}: the table says it is cited by {recorded[(f, r)][0]}, the rules by {rules_}"
                 for (f, r), rules_ in cited.items() if (f, r) in recorded and recorded[(f, r)][0] != rules_]
    return problems


def changed_sections(text):
    changed = []
    for (file, ref), (citing, recorded) in recorded_sections(text).items():
        section = read_section(file, ref)
        if section is not None and fingerprint(section) != recorded:
            changed.append(f"{file}: {ref} (cited by {'; '.join(citing)}): {recorded} -> {fingerprint(section)}")
    return changed


CHANGED_MESSAGE = ("These guideline sections changed since the rules were checked against them. Check the "
                   "rules that cite each one, update them and their cases where needed, then update the "
                   "fingerprints in {doc}:\n  ")
