"""Runs every case in conversion-rules.md through the converter, and checks that each
rule names its basis in the Editorial Guidelines and that the cited guideline sections
have not changed since the rules were last checked against them.

Run with: pytest specification/tools/semantic/tests
Print the current Guideline Sections table with: python3 tests/test_conversion_rules.py
"""

import hashlib
import html
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from conversion_fixture import ENTRIES  # noqa: E402
from registry import TYPES, Registry  # noqa: E402
from tag_sources import convert_file, set_front_matter  # noqa: E402

RULES_DOC = HERE.parent / "conversion-rules.md"
GUIDELINES = HERE.parents[3] / "guidelines" / "contributors" / "editorial-guidelines.md"
GUIDELINES_LINK = "../../../guidelines/contributors/editorial-guidelines.md"
FIRST_RULE_GROUP = "Translations"
END_OF_RULES = "Guideline Sections"
FIELDS = ("File", "Kinds", "Before", "After", "Review")


def slug(heading):
    """GitHub's anchor for a heading."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


# ---------------------------------------------------------------- reading the rules

def parse_rules(text):
    """Return {rule name: {"basis": line, "cases": [case, ...]}} for the H3 rule sections."""
    rules, group, rule, fence = {}, None, None, None
    block = []
    for line in text.splitlines():
        if fence:
            if line == fence:
                if rule and block and block[0].startswith("File:"):
                    rules[rule]["cases"].append(parse_case(block, rule, len(rules[rule]["cases"]) + 1))
                fence, block = None, []
            else:
                block.append(line)
            continue
        opening = re.match(r"^(`{3,})text$", line)
        if opening:
            fence = opening.group(1)
            continue
        if line.startswith("## "):
            group = line[3:].strip()
            rule = None
        elif line.startswith("### "):
            in_rules = group is not None and group != END_OF_RULES and (
                group == FIRST_RULE_GROUP or rules)
            rule = line[4:].strip() if in_rules else None
            if rule:
                rules[rule] = {"basis": None, "cases": []}
        elif rule and line.startswith("**Basis:**"):
            rules[rule]["basis"] = line
    return rules


def parse_case(lines, rule, number):
    case = {"rule": rule, "id": f"{rule} {number}", "kinds": list(TYPES), "review": []}
    field, value = None, []

    def finish():
        if field is None:
            return
        text = "\n".join(value) + "\n" if value else ""
        if field == "File":
            case["file"] = text.strip()
        elif field == "Kinds":
            case["kinds"] = [k.strip() for k in text.split(",")]
        elif field == "Review":
            case["review"].append(text.strip())
        else:
            case[field.lower()] = text

    for line in lines:
        match = re.match(rf"^({'|'.join(FIELDS)}):(?: (.*))?$", line)
        if match:
            finish()
            field, value = match.group(1), [match.group(2)] if match.group(2) is not None else []
        else:
            value.append(line)
    finish()
    if case.get("after", "").strip() == "unchanged":
        case["after"] = case["before"]
    return case


RULES = parse_rules(RULES_DOC.read_text(encoding="utf-8"))
CASES = [case for rule in RULES.values() for case in rule["cases"]]


def convert(case):
    """The converter's output for a case, with its report items."""
    tagger, text, _ = convert_file(Registry(ENTRIES), case["file"], case["before"], case["kinds"])
    if not re.match(r"---\n(?:.*\n)*?semantic:", case["after"]):
        text = set_front_matter(text, semantic={})  # the case leaves out the semantic: status
    return text, tagger.review


# ---------------------------------------------------------------- the cases

def test_rules_were_found():
    assert len(RULES) >= 10, f"found only {sorted(RULES)} in {RULES_DOC.name}"


@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_case(case):
    text, review = convert(case)
    assert text == case["after"]
    for expected in case["review"]:
        assert any(expected in item for item in review), f"no review item contains {expected!r}: {review}"


@pytest.mark.parametrize("rule", sorted(RULES))
def test_rule_has_cases_both_ways(rule):
    """Each rule shows what it converts and what it leaves for a person or as written."""
    cases = RULES[rule]["cases"]
    assert any(c["after"] != c["before"] for c in cases), f"{rule}: no case that converts"
    assert any(c["after"] == c["before"] or c["review"] for c in cases), \
        f"{rule}: no case left as written or reported for review"


# ---------------------------------------------------------------- the basis

def basis_refs(line):
    return re.findall(r"\[([^\]]+)\]\(([^)]+)\)", line or "")


@pytest.mark.parametrize("rule", sorted(RULES))
def test_rule_names_its_basis(rule):
    line = RULES[rule]["basis"]
    assert line, f"{rule}: no **Basis:** line"
    refs = basis_refs(line)
    assert refs or "None" in line, f"{rule}: the basis cites no guideline section and does not say None"
    for ref, target in refs:
        heading = ref.split(" > ")[0]
        assert target == f"{GUIDELINES_LINK}#{slug(heading)}", f"{rule}: {ref} links to {target}"


# ---------------------------------------------------------------- the guideline sections

def guideline_section(text, ref):
    """The text of a heading's section, or of an item under it ("Heading > Label")."""
    heading, _, label = ref.partition(" > ")
    lines = text.splitlines()
    start = next((i for i, line in enumerate(lines) if re.match(r"^#+ ", line)
                  and line.lstrip("#").strip() == heading), None)
    if start is None:
        return None
    level = len(lines[start]) - len(lines[start].lstrip("#"))
    end = next((i for i in range(start + 1, len(lines)) if re.match(r"^#{1,%d} " % level, lines[i])), len(lines))
    section = lines[start:end]
    if not label:
        return "\n".join(section)
    for i, line in enumerate(section):
        plain = html.unescape(re.sub(r"<[^>]+>", "", line)).strip()
        if re.match(rf"^\* \*\*{re.escape(label)}(:\*\*|\*\*:)", plain):
            # A bold-labelled list item with its nested items and notes, up to the next
            # unindented line (another item, a paragraph, or a heading)
            stop = next((j for j in range(i + 1, len(section))
                         if section[j] and not section[j].startswith((" ", ">"))), len(section))
            return "\n".join(section[i:stop])
        if "<strong>" in line and re.match(rf"^{re.escape(label)}:?$", plain):
            # A row of an HTML table, from its <tr> to its </tr>
            first = max(j for j in range(i + 1) if "<tr>" in section[j])
            last = next(j for j in range(i, len(section)) if "</tr>" in section[j])
            return "\n".join(section[first:last + 1])
    return None


def fingerprint(section):
    return hashlib.sha256(" ".join(section.split()).encode("utf-8")).hexdigest()[:12]


def cited_sections():
    cited = {}
    for rule, data in RULES.items():
        for ref, _ in basis_refs(data["basis"]):
            cited.setdefault(ref, []).append(rule)
    return cited


def recorded_sections():
    text = RULES_DOC.read_text(encoding="utf-8")
    table = text.split(f"## {END_OF_RULES}", 1)[1].split("\n## ", 1)[0]
    rows = {}
    for line in table.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and cells[2].startswith("`"):
            rows[cells[0]] = ([c.strip() for c in cells[1].split(";")], cells[2].strip("`"))
    return rows


def current_table():
    guidelines = GUIDELINES.read_text(encoding="utf-8")
    rows = []
    for ref, rules in sorted(cited_sections().items()):
        section = guideline_section(guidelines, ref)
        rows.append(f"| {ref} | {'; '.join(rules)} | `{fingerprint(section) if section else 'missing'}` |")
    return rows


def test_every_cited_section_exists():
    guidelines = GUIDELINES.read_text(encoding="utf-8")
    missing = [ref for ref in cited_sections() if guideline_section(guidelines, ref) is None]
    assert not missing, f"cited but not found in {GUIDELINES.name}: {missing}"


def test_guideline_sections_table_lists_every_citation():
    recorded = recorded_sections()
    cited = cited_sections()
    assert sorted(recorded) == sorted(cited), "the Guideline Sections table and the rules' Basis lines disagree"
    for ref, rules in cited.items():
        assert recorded[ref][0] == rules, f"{ref}: the table says it is cited by {recorded[ref][0]}, the rules by {rules}"


def test_guideline_sections_have_not_changed():
    guidelines = GUIDELINES.read_text(encoding="utf-8")
    changed = []
    for ref, (rules, recorded) in recorded_sections().items():
        section = guideline_section(guidelines, ref)
        if section is not None and fingerprint(section) != recorded:
            changed.append(f"{ref} (cited by {'; '.join(rules)}): {recorded} -> {fingerprint(section)}")
    assert not changed, (
        "These Editorial Guidelines sections changed since the conversion rules were checked against them. "
        "Check the rules that cite each one, update them and their cases where needed, then update the "
        "fingerprints in conversion-rules.md:\n  " + "\n  ".join(changed))


if __name__ == "__main__":
    print("| Section | Cited by | Fingerprint |\n| :--- | :--- | :--- |")
    print("\n".join(current_table()))
