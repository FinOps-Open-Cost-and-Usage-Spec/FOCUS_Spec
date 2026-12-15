"""Tests for tag_sources.py's kind filter, conversion status, and check mode.
Run with: pytest specification/tools/semantic/tests"""

import json
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from registry import Registry  # noqa: E402
from tag_sources import Tagger, check, convert_file, set_front_matter  # noqa: E402
from test_resolve_semantic import ENTRIES  # noqa: E402

SCRIPT = HERE.parent / "tag_sources.py"
CU = "datasets/cost_and_usage"
COLUMN_FILE = f"{CU}/columns/billedcost.md"
LINE = "ChargeCategory MUST be null for a *charge*.\n"


def convert(text, kinds=None, path=COLUMN_FILE, heuristic=False):
    return Tagger(Registry(ENTRIES), path, kinds=kinds, heuristic=heuristic).run(text)


def test_all_kinds_by_default():
    assert convert(LINE, heuristic=True) == "[ChargeCategory](#col) MUST be null for a [charge](#term).\n"


def test_kinds_limit_what_is_converted():
    assert convert(LINE, ["col"], heuristic=True) == "[ChargeCategory](#col) MUST be null for a *charge*.\n"
    assert convert(LINE, ["term"], heuristic=True) == "ChargeCategory MUST be null for a [charge](#term).\n"


def test_certain_conversion_applies_only_the_certain_rules():
    """Italics, one-word IDs, Display Names, and the file's own values wait for the review step."""
    text = 'ChargeCategory and Tags and Charge Category and "Usage" for a *charge*.\n'
    assert convert(text, path=f"{CU}/columns/chargecategory.md") == (
        '[ChargeCategory](#col) and Tags and Charge Category and "Usage" for a *charge*.\n')
    assert convert(text, path=f"{CU}/columns/chargecategory.md", heuristic=True) == (
        '[ChargeCategory](#col) and [Tags](#col) and [Charge Category](#col) and ["Usage"](#val:ChargeCategory) '
        'for a [charge](#term).\n')


def test_a_link_with_a_title_is_left_as_written():
    text = 'See [Charge Category](https://example.org "details") and ChargeCategory.\n'
    assert convert(text, heuristic=True) == (
        'See [Charge Category](https://example.org "details") and [ChargeCategory](#col).\n')


def test_a_plural_is_not_tagged_as_a_shorter_name():
    entries = [
        {"type": "ds", "id": "InvoiceDetail", "display": "Invoice Detail", "aliases": [],
         "anchor": "datamodel.invoicedetail", "source": "datasets/invoice_detail/dataset.md"},
        {"type": "col", "id": "InvoiceDetailId", "display": "Invoice Detail ID", "dataset": "InvoiceDetail",
         "aliases": [], "anchor": "datamodel.invoicedetail.invoicedetailid",
         "source": "datasets/invoice_detail/columns/invoicedetailid.md"},
    ]
    tagger = Tagger(Registry(entries), "datasets/invoice_detail/columns/invoicedetailid.md", heuristic=True)
    assert tagger.run("Invoice Detail IDs are distinct.\n") == "Invoice Detail IDs are distinct.\n"
    assert any('plural display name "Invoice Detail IDs"' in item for item in tagger.review)


def test_hand_written_links_of_other_kinds_stay():
    text = "See [*charge*](#glossary:charge) and [Charge Category](#datamodel.costandusage.chargecategory).\n"
    assert convert(text, ["col"]) == "See [*charge*](#glossary:charge) and [Charge Category](#col).\n"



def test_link_attribute_counts_mentions_the_conversion_leaves():
    """A hand-written link of a kind not being converted still counts as the first occurrence,
    so a later link to the same entity keeps its link with {.link}."""
    text = "See [*charge*](#glossary:charge). Each [*charge*](#glossary:charge) is billed.\n"
    assert convert(text, ["term"]) == "See [charge](#term). Each [charge](#term){.link} is billed.\n"
    text = ("See [Charge Category](#datamodel.costandusage.chargecategory).\n"
            "## [Charge Category](#datamodel.costandusage.chargecategory)\n"
            "Then [Charge Category](#datamodel.costandusage.chargecategory).\n")
    assert convert(text) == ("See [Charge Category](#col).\n"
                             "## [Charge Category](#datamodel.costandusage.chargecategory)\n"
                             "Then [Charge Category](#col){.link}.\n")


def test_link_attribute_restarts_in_each_glossary_entry():
    text = ('<a name="glossary:a"></a>\nA [Charge Category](#datamodel.costandusage.chargecategory).\n'
            '<a name="glossary:b"></a>\nB [Charge Category](#datamodel.costandusage.chargecategory).\n')
    out = convert(text, path="glossary.md")
    assert "{.link}" not in out
    assert out.count("[Charge Category](#col") == 2


def test_set_front_matter_keeps_other_keys():
    text = "---\naliases: [bill]\nsemantic:\n  term: reviewed\n---\n\n# Title\n"
    result = set_front_matter(text, semantic={"col": "mechanical", "term": "reviewed"})
    assert result == "---\naliases: [bill]\nsemantic:\n  col: mechanical\n  term: reviewed\n---\n\n# Title\n"
    assert set_front_matter("# Title\n", semantic={"col": "mechanical"}) == \
        "---\nsemantic:\n  col: mechanical\n---\n\n# Title\n"
    assert set_front_matter("# Title\n") == "# Title\n"


@pytest.fixture
def spec(tmp_path):
    registry = tmp_path / "registry.json"
    registry.write_text(json.dumps(ENTRIES), encoding="utf-8")
    source = tmp_path / COLUMN_FILE
    source.parent.mkdir(parents=True)
    source.write_text("# Billed Cost\n\n" + LINE, encoding="utf-8")
    return tmp_path, registry, source


def tag(spec, *args):
    spec_dir, registry, source = spec
    return subprocess.run([sys.executable, str(SCRIPT), "--registry", str(registry), "--spec-dir", str(spec_dir),
                           *args, str(source)], capture_output=True, text=True)


def test_conversion_records_mechanical_status(spec):
    assert tag(spec, "--kinds", "col").returncode == 0
    assert spec[2].read_text(encoding="utf-8") == (
        "---\nsemantic:\n  col: mechanical\n---\n\n# Billed Cost\n\n"
        "[ChargeCategory](#col) MUST be null for a *charge*.\n")


def test_reviewed_status_is_kept(spec):
    source = spec[2]
    source.write_text("---\nsemantic:\n  col: reviewed\n---\n\n" + source.read_text(encoding="utf-8"),
                      encoding="utf-8")
    tag(spec, "--kinds", "col,term")
    assert source.read_text(encoding="utf-8").startswith(
        "---\nsemantic:\n  col: reviewed\n  term: mechanical\n---\n")


def test_check_passes_after_conversion_and_reports_a_later_plain_reference(spec):
    source = spec[2]
    tag(spec, "--kinds", "col")
    assert tag(spec, "--check").returncode == 0
    source.write_text(source.read_text(encoding="utf-8") + "ChargeCategory is a column.\n", encoding="utf-8")
    result = tag(spec, "--check")
    assert result.returncode == 1
    assert f"{COLUMN_FILE}:9: ERROR FOCUS021" in result.stderr
    assert "[ChargeCategory](#col) is a column." in result.stderr
    # --check changes nothing
    assert source.read_text(encoding="utf-8").endswith("ChargeCategory is a column.\n")


def test_check_ignores_files_without_listed_kinds(spec):
    assert tag(spec, "--check").returncode == 0


def test_check_reruns_only_the_certain_rules(spec):
    """A heuristic proposal a person reverted stays reverted; a certain rule still applies to a
    kind listed as reviewed."""
    source = spec[2]
    source.write_text("Tags are key-value pairs.\n", encoding="utf-8")
    tag(spec, "--kinds", "col", "--heuristic")
    assert "[Tags](#col) are key-value pairs." in source.read_text(encoding="utf-8")
    source.write_text("---\nsemantic:\n  col: reviewed\n---\n\nTags are key-value pairs.\n", encoding="utf-8")
    assert tag(spec, "--check").returncode == 0
    source.write_text("---\nsemantic:\n  col: reviewed\n---\n\nChargeCategory\n", encoding="utf-8")
    assert tag(spec, "--check").returncode == 1


def test_kinds_already_mechanical_are_converted_again():
    """Converting val and then col leaves the file passing its check: the second run also reruns val."""
    original = 'ChargeCategory is "Usage".\n'
    _, first, _ = convert_file(Registry(ENTRIES), COLUMN_FILE, original, ["val"])
    _, second, _ = convert_file(Registry(ENTRIES), COLUMN_FILE, first, ["col"])
    assert second.endswith('[ChargeCategory](#col) is ["Usage"](#val:CostAndUsage.ChargeCategory).\n')
    assert check(Registry(ENTRIES), COLUMN_FILE, second) == 0


def test_a_rerun_after_inferring_from_a_qualified_id_changes_nothing():
    entries = [*ENTRIES, {"type": "ds", "id": "InvoiceDetail", "display": "Invoice Detail", "aliases": [],
                          "anchor": "datamodel.invoicedetail", "source": "datasets/invoice_detail/dataset.md"}]
    original = "InvoiceDetail.BilledCost and BilledCost.\n"
    _, converted, _ = convert_file(Registry(entries), "appendix/example.md", original, ["col"], heuristic=True)
    _, again, _ = convert_file(Registry(entries), "appendix/example.md", converted, ["col"], heuristic=True)
    assert again == converted


def test_empty_kinds_are_rejected(spec):
    result = tag(spec, "--kinds", "")
    assert result.returncode == 2
    assert "names no kind" in result.stderr


def test_unknown_kind_is_rejected(spec):
    result = tag(spec, "--kinds", "column")
    assert result.returncode == 2
    assert "unknown kind" in result.stderr
