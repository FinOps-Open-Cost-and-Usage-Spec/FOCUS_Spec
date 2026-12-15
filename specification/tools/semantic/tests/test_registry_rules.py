"""Runs every case in registry-rules.md through build_registry.py, and checks that each
rule names its basis in the guidelines and that the cited guideline sections have not
changed since the rules were last checked against them.

Each case is a small specification tree: the base files below plus the files the case
lists. The registry entries read from the case's files, and every finding, must match
the case exactly.

Run with: pytest specification/tools/semantic/tests
Print the current Guideline Sections table with: python3 tests/test_registry_rules.py
"""

import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
import rules_doc  # noqa: E402
from build_registry import Diagnostics, Source, check_names, check_requirements_model, collect  # noqa: E402

DOC = rules_doc.TOOLS / "registry-rules.md"
TEXT = DOC.read_text(encoding="utf-8")
RULES = rules_doc.parse_rules(TEXT, "Entity Kinds")

# The files every case starts from. They define one dataset and nothing else, and report nothing.
BASE = {
    "datasets/data_model.md": "# Data Model\n",
    "datasets/costandusage/dataset.md":
        "# Cost and Usage\n\n## Dataset ID\n\nCostAndUsage\n\n## Display Name\n\nCost and Usage\n",
    "attributes/attributes_overview.md": "# Attributes\n",
    "operating_model_conditions/operating_model_conditions_overview.md": "# Operating Model Conditions\n",
    "schemas/schemas.mdpp": "# Schemas\n",
    "metadata/metadata_overview.md": "# Metadata\n",
    "glossary.md": "# Glossary\n",
}


class Collected(Diagnostics):
    def __init__(self):
        super().__init__()
        self.findings = []

    def report(self, level, code, source, message):
        self.counts[level] += 1
        self.codes[code] = self.codes.get(code, 0) + 1
        self.findings.append(f"{level} {code} {message}")


def parse_case(lines, rule, number):
    case = {"rule": rule, "id": f"{rule} {number}", "files": {}, "entries": [], "findings": []}
    for field, text in rules_doc.split_fields(lines, ("File", "Entries", "Findings")):
        if field == "File":
            path, _, content = text.partition("\n")
            case["files"][path.strip()] = content
        elif field == "Entries":
            case["entries"] = [] if text.strip() == "none" else [json.loads(l) for l in text.splitlines() if l.strip()]
        elif field == "Findings":
            case["findings"] = [] if text.strip() == "none" else [l.strip() for l in text.splitlines() if l.strip()]
    return case


CASES = {rule: [parse_case(block, rule, n) for n, block in enumerate(data["blocks"], 1)]
         for rule, data in RULES.items()}
ALL_CASES = [case for cases in CASES.values() for case in cases]


def build(tmp_path, files):
    """The registry entries read from files (over the base tree), and every finding."""
    for path, content in {**BASE, **files}.items():
        target = tmp_path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    diag = Collected()
    entities = collect(Source(tmp_path), diag)
    check_names(entities, diag)
    if (tmp_path / "requirements_model").is_dir():
        check_requirements_model(entities, tmp_path, "latest", diag)
    own = [e for e in entities if e["source"].partition("#")[0] in files]
    return own, diag.findings


def test_rules_were_found():
    assert len(RULES) >= 9, f"found only {sorted(RULES)} in {DOC.name}"


def test_base_tree_reports_nothing(tmp_path):
    entities, findings = build(tmp_path, {})
    assert findings == []


@pytest.mark.parametrize("case", ALL_CASES, ids=[c["id"] for c in ALL_CASES])
def test_case(case, tmp_path):
    entities, findings = build(tmp_path, case["files"])
    assert sorted(entities, key=json.dumps) == sorted(case["entries"], key=json.dumps)
    unmatched = list(findings)
    for expected in case["findings"]:
        match = next((f for f in unmatched if f.startswith(expected) or
                      (f.split(" ", 2)[:2] == expected.split(" ", 2)[:2] and expected.split(" ", 2)[2] in f)), None)
        assert match, f"no finding matches {expected!r}; findings: {findings}"
        unmatched.remove(match)
    assert not unmatched, f"findings the case does not list: {unmatched}"


@pytest.mark.parametrize("rule", sorted(RULES))
def test_rule_has_a_case(rule):
    assert CASES[rule], f"{rule}: no case"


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
