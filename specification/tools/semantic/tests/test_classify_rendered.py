"""Tests for classify_rendered.py, which sorts differences between two assembled specifications.
Run with: pytest specification/tools/semantic/tests"""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "classify_rendered.py"


def classify(tmp_path, base, current):
    (tmp_path / "base.md").write_text(base + "\n", encoding="utf-8")
    (tmp_path / "current.md").write_text(current + "\n", encoding="utf-8")
    detail = tmp_path / "detail.tsv"
    subprocess.run([sys.executable, str(SCRIPT), str(tmp_path / "base.md"), str(tmp_path / "current.md"),
                    "--detail", str(detail)], check=True, capture_output=True)
    return [line.split("\t")[0] for line in detail.read_text(encoding="utf-8").splitlines()]


@pytest.mark.parametrize("base,current,expected", [
    ("A [Billed Cost](#a) and Billed Cost.", "A [Billed Cost](#a) and Billed Cost.", []),
    ("Billed Cost is set.", "[Billed Cost](#a) is set.", ["link added"]),
    ("[Billed Cost](#a) is set.", "Billed Cost is set.", ["link removed"]),
    ("A [*charge*](#a).", "A *charge*.", ["link removed"]),
    ("A charge.", "A *charge*.", ["italics"]),
    # An underscore inside a word is text, not emphasis
    ("Use x_custom.", "Use xcustom.", ["text changed"]),
    ("Use _custom_.", "Use *custom*.", ["italics"]),
    # Links are compared in order
    ("[BilledCost](#a) and [BilledCost](#b).", "[BilledCost](#b) and [BilledCost](#a).",
     ["link retargeted", "link retargeted"]),
    ("A [Billed Cost](#a) and Billed Cost.", "A Billed Cost and [Billed Cost](#a).", ["other"]),
])
def test_classification(tmp_path, base, current, expected):
    assert classify(tmp_path, base, current) == expected
