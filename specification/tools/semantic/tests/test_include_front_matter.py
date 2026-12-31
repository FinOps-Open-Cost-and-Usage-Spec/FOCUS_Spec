"""Front matter never reaches the assembled specification.

Front matter (aliases:, dataset:, semantic:) is metadata for the semantic tag tools.
markdown-pp's Include module (vendored/MarkdownPP/Modules/Include.py) drops it from
every included file, in both build modes, so it is never published in spec.md or
spec.html. Run with: pytest specification/tools/semantic/tests
"""

import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[4]
MARKDOWN_PP = REPO / "vendored" / "bin" / "markdown-pp"

GLOSSARY = """---
aliases:
  covered-charge: [covered]
  charge: [charged item, line item]
---

# Glossary

<a name="glossary:charge"><b>Charge</b></a>

A row in a FOCUS dataset.
"""

COLUMN = """---
aliases: [billed amount]
semantic:
  col: mechanical
---

# Billed Cost

The cost that is invoiced.
"""


def assemble(tmp_path, semantic):
    (tmp_path / "glossary.md").write_text(GLOSSARY, encoding="utf-8")
    (tmp_path / "billedcost.md").write_text(COLUMN, encoding="utf-8")
    (tmp_path / "spec.mdpp").write_text('!INCLUDE "glossary.md"\n\n!INCLUDE "billedcost.md"\n', encoding="utf-8")
    env = {**os.environ, "PYTHONPATH": str(REPO / "vendored")}
    env.pop("FOCUS_SEMANTIC", None)
    if semantic:
        env["FOCUS_SEMANTIC"] = "1"
    subprocess.run([sys.executable, str(MARKDOWN_PP), "spec.mdpp", "-o", "out.md"],
                   cwd=tmp_path, env=env, check=True, capture_output=True)
    return (tmp_path / "out.md").read_text(encoding="utf-8")


@pytest.mark.parametrize("semantic", [False, True], ids=["default build", "make semantic=1"])
def test_front_matter_is_dropped(tmp_path, semantic):
    out = assemble(tmp_path, semantic)
    for front_matter_text in ("---", "aliases:", "covered-charge:", "charged item", "billed amount",
                              "semantic:", "col: mechanical"):
        assert front_matter_text not in out, f"{front_matter_text!r} reached the assembled text"
    # The files' content is kept
    assert '<a name="glossary:charge"><b>Charge</b></a>' in out
    assert "The cost that is invoiced." in out


def test_file_markers_only_with_semantic(tmp_path):
    assert "focus:begin" not in assemble(tmp_path, semantic=False)
    marked = assemble(tmp_path, semantic=True)
    assert "<!-- focus:begin glossary.md -->" in marked
    assert "<!-- focus:end billedcost.md -->" in marked
