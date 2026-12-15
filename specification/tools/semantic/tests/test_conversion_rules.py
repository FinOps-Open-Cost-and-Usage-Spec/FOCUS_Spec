"""Runs every case in conversion-rules.md through the converter, and checks that each
rule names its basis in the guidelines and that the cited guideline sections have not
changed since the rules were last checked against them.

Run with: pytest specification/tools/semantic/tests
Print the current Guideline Sections table with: python3 tests/test_conversion_rules.py
"""

import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import rules_doc  # noqa: E402
from conversion_fixture import ENTRIES  # noqa: E402
from registry import TYPES, Registry  # noqa: E402
from tag_sources import convert_file, set_front_matter  # noqa: E402

DOC = rules_doc.TOOLS / "conversion-rules.md"
TEXT = DOC.read_text(encoding="utf-8")
RULES = rules_doc.parse_rules(TEXT, "Certain Rules")
STEPS = ("Certain", "Heuristic", "Both")


def parse_case(lines, rule, number):
    case = {"rule": rule, "id": f"{rule} {number}", "kinds": list(TYPES), "review": [],
            "step": RULES[rule].get("step")}
    for field, text in rules_doc.split_fields(lines, ("File", "Step", "Kinds", "Before", "After", "Review")):
        if field == "Step":
            case["step"] = text.strip()
        elif field == "File":
            case["file"] = text.strip()
        elif field == "Kinds":
            case["kinds"] = [k.strip() for k in text.split(",")]
        elif field == "Review":
            case["review"].append(text.strip())
        else:
            case[field.lower()] = text
    if case.get("after", "").strip() == "unchanged":
        case["after"] = case["before"]
    return case


CASES = {rule: [parse_case(block, rule, n) for n, block in enumerate(data["blocks"], 1)]
         for rule, data in RULES.items()}
ALL_CASES = [case for cases in CASES.values() for case in cases]


def convert(case):
    """The converter's output for a case, with its report items. A case runs in its rule's step;
    the review step (heuristic) also applies the certain rules, so a rule for both runs there."""
    heuristic = case["step"] != "Certain"
    tagger, text, _ = convert_file(Registry(ENTRIES), case["file"], case["before"], case["kinds"], heuristic)
    if not re.match(r"---\n(?:.*\n)*?semantic:", case["after"]):
        text = set_front_matter(text, semantic={})  # the case leaves out the semantic: status
    return text, tagger.review


def test_rules_were_found():
    assert len(RULES) >= 10, f"found only {sorted(RULES)} in {DOC.name}"


@pytest.mark.parametrize("case", ALL_CASES, ids=[c["id"] for c in ALL_CASES])
def test_case(case):
    text, review = convert(case)
    assert text == case["after"]
    for expected in case["review"]:
        assert any(expected in item for item in review), f"no review item contains {expected!r}: {review}"


@pytest.mark.parametrize("rule", sorted(RULES))
def test_rule_has_cases_both_ways(rule):
    """Each rule shows what it converts and what it leaves for a person or as written."""
    cases = CASES[rule]
    assert any(c["after"] != c["before"] for c in cases), f"{rule}: no case that converts"
    assert any(c["after"] == c["before"] or c["review"] for c in cases), \
        f"{rule}: no case left as written or reported for review"


@pytest.mark.parametrize("rule", sorted(RULES))
def test_rule_names_its_step(rule):
    assert RULES[rule].get("step") in STEPS, f"{rule}: **Step:** must be one of {', '.join(STEPS)}"


@pytest.mark.parametrize("rule", sorted(RULES))
def test_rule_names_its_basis(rule):
    assert not rules_doc.check_basis(rule, RULES[rule]["basis"])


def test_every_cited_section_exists():
    assert not rules_doc.missing_sections(RULES)


def test_guideline_sections_table_lists_every_citation():
    assert not rules_doc.table_problems(RULES, TEXT)


def test_guideline_sections_have_not_changed():
    changed = rules_doc.changed_sections(TEXT)
    assert not changed, rules_doc.CHANGED_MESSAGE.format(doc=DOC.name) + "\n  ".join(changed)


if __name__ == "__main__":
    print(rules_doc.current_table(RULES))
