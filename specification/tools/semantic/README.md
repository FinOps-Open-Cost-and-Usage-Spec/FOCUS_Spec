# Semantic Tag Tools

These scripts let the specification source state which FOCUS entity a reference means, using semantic tags such as `[BilledCost](#col)` and `[charges](#term)`, and check those references when the build runs with `semantic=1` (FR #2779). For how to write tags and the `semantic:` front matter, see [Semantic Tags](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags) in the Editorial Guidelines.

Semantic tags apply to FOCUS 1.6 and later. Text without tags passes through the build unchanged, so tagged and untagged files can coexist. The build steps are off by default; see [How the Build Uses Them](#how-the-build-uses-them).

## Scripts

| Script | What it does | When it runs |
| :--- | :--- | :--- |
| `build_registry.py` | Reads every entity from the file that defines it (columns, allowed values, datasets, attributes, operating model conditions, JSON objects and schemas, metadata, glossary terms) and writes the entity registry as JSON. Checks each definition's structure (REG codes). | `make semantic=1` |
| `tag_sources.py` | Converts references written in today's conventions to tags and records each converted kind in the file's `semantic:` front matter. By default it applies only the certain rules; with `--heuristic`, also the heuristic rules, whose changes are proposals for a person. With `--check`, changes nothing and reports each line the certain rules would still convert for a kind the file lists (FOCUS021). | `--check` with `make semantic=1`; conversion by hand |
| `resolve_semantic.py` | Turns tags into today's links and italics in the assembled specification and checks every tag (FOCUS codes). | `make semantic=1` |
| `registry.py` | Shared lookups: which entity a tag names, in which dataset or metadata collection. | Imported by the scripts above |
| `convert_all.sh` | Runs `tag_sources.py` on the files the build includes, optionally limited to paths and tag kinds. | By hand |
| `compare_rendered.sh` | Builds the published `spec.md` for a base commit and for the working tree, and lists every changed line. | By hand |
| `classify_rendered.py` | Sorts each difference between two `spec.md` files into whitespace, link added, link removed, link retargeted, italics, text changed, or other. Called by `compare_rendered.sh`. | By hand |

Each script's docstring describes its options in full. How `build_registry.py` finds each kind of entity, and the guideline sections that justify it, are in [Registry Rules](registry-rules.md). The rules `tag_sources.py` converts by, each with its basis in the Editorial Guidelines and the cases it must handle, and the two-step conversion process, are in [Conversion Rules](conversion-rules.md). The semantic review in the second step follows [Semantic Review](semantic-review.md).

## How the Build Uses Them

The steps are off by default. Without `semantic=1`, the build runs exactly as it did before these tools: markdown-pp writes `spec.md` directly and none of the scripts run. A tag in the source is then published as written, so specification files stay untagged until the steps are on by default.

`make semantic=1` in `specification/` runs these steps after the existing lint and include checks:

1. `build_registry.py` writes `semantic-registry.json` and reports definition findings. The build skips the Requirements Model comparison (REG017).
2. `tag_sources.py --check` checks the conversion status of every source file.
3. markdown-pp assembles `spec.semantic.md`, marking where each included file begins and ends (`FOCUS_SEMANTIC=1`) and dropping front matter.
4. `resolve_semantic.py` resolves the tags into `spec.md`, which Pandoc then turns into `spec.html`.

`spec.semantic.md` and `semantic-registry.json` are build outputs and are not committed. `make force=1` reports errors without stopping the build. Make does not rebuild an up-to-date `spec.md` when only the flag changes, so run `make clean` when switching between the two modes.

## Common Commands

Run these from `specification/`, with the Python environment from `requirements.txt` active.

Write the registry to stdout, with the findings on stderr:

```bash
python3 tools/semantic/build_registry.py --spec-dir . --out - --rm-release none
```

Compare the specification with the Requirements Model before a model release (fails on any REG017 finding):

```bash
make check-requirements-model
```

Step 1, the certain conversion, for one area or only some tag kinds. The report is written to `tools/semantic/build/convert-run.txt`:

```bash
tools/semantic/convert_all.sh datasets/billing_period
tools/semantic/convert_all.sh --kinds col,term datasets/billing_period
```

Step 2, the review: apply the heuristic rules as proposals, then decide each one in the diff and run the [Semantic Review](semantic-review.md) on each file:

```bash
tools/semantic/convert_all.sh --heuristic datasets/billing_period
```

Check converted files without changing them:

```bash
python3 tools/semantic/tag_sources.py --check --registry semantic-registry.json datasets/billing_period/columns/*.md
```

Compare the published output with the merge base of this branch and `origin/working_draft_interim`, after a conversion. The full list is in `tools/semantic/build/compare/classification.tsv`:

```bash
tools/semantic/compare_rendered.sh
```

Everything the scripts write under `tools/semantic/build/` is ignored by git.

## Tests

The tests run locally with pytest. Running them in CI is proposed in #2867. `test_include_front_matter.py` checks that front matter, such as aliases, never reaches the assembled specification. `test_registry_rules.py` and `test_conversion_rules.py` run every case in [Registry Rules](registry-rules.md) and [Conversion Rules](conversion-rules.md), and fail when a guideline section either document cites has changed since the rules were checked against it.

```bash
python3 -m pytest specification/tools/semantic/tests
```

Run the command from the repository root.

## Check Codes

An error stops the build unless `make force=1` is used. Warnings and information are reported and do not stop it. A finding means two places disagree; it does not say which one is wrong.

### Definition Checks

Reported by `build_registry.py`.

| Code | Level | Finding |
| :--- | :--- | :--- |
| REG001 | Error | A column file has no Column ID or no Display Name section |
| REG002 | Warning | A column file's H1 differs from its Display Name |
| REG003 | Warning | A Column ID is not PascalCase |
| REG004 | Warning | An Allowed Values table has no "Value" column and no column headed with the Display Name, so its values cannot be referenced |
| REG005 | Warning | The same allowed value is listed twice for one column |
| REG006 | Warning | A glossary key does not match its term |
| REG007 | Warning | The Content Constraints "Dataset" row does not name the column's own dataset |
| REG008 | Error | A name or alias is shared by two entities of the same kind |
| REG009 | Info | A name or alias is shared by entities of different kinds, so tags must state the kind |
| REG010 | Error | A glossary anchor is malformed, so its term would be dropped |
| REG011 | Warning | Unknown front matter key in a defining file, or an alias for an unknown glossary key |
| REG012 | Warning | A file under `datasets/` declares a dataset in front matter |
| REG013 | Error | An ID section without its name section, or the reverse, or a definition file with neither |
| REG014 | Warning | A dataset, attribute, operating model condition, or metadata file's H1, or a JSON object's heading, differs from its name |
| REG016 | Warning | A file or folder that defines an entity is not named after its ID in lowercase |
| REG017 | Warning | The specification and the Requirements Model disagree on an entity (only with `make check-requirements-model`, where it fails) |

### Tag Checks

Reported by `resolve_semantic.py`, except FOCUS021, which `tag_sources.py --check` reports.

| Code | Level | Finding |
| :--- | :--- | :--- |
| FOCUS001 | Error | A tag names no entity, or a column that several datasets define without a qualifier |
| FOCUS003 | Warning | A requirement names an entity by its Display Name, where normative text uses its ID |
| FOCUS004 | Error | An untagged ColumnId, only in files that list `col: reviewed` |
| FOCUS008 | Error | A value tag names a value its column does not allow |
| FOCUS010 | Error | Front matter names an unknown dataset |
| FOCUS011 | Warning | The tag text names a different entity than the tag's explicit ID |
| FOCUS012 | Warning | The tag text and the entity's ID or Display Name differ only in case |
| FOCUS013 | Warning | A glossary term is written in a case the glossary conventions do not allow |
| FOCUS014 | Error | A value tag's text is not in double quotes |
| FOCUS015 | Info | A value tag sits on a line that does not name its column; a reviewer checks that the tag names the right column |
| FOCUS016 | Error | Emphasis inside a tag; the build sets the style |
| FOCUS017 | Error | A tag in a heading |
| FOCUS018 | Error | An explicit ID the tag text already gives, or a dataset qualifier that names the file's own dataset |
| FOCUS019 | Error | A requirement mixes ColumnIds and Display Names |
| FOCUS020 | Error | `semantic:` front matter names an unknown kind or status |
| FOCUS021 | Error | A file lists a kind in `semantic:`, but rerunning the certain conversion rules would change a line (`tag_sources.py --check`) |
| FOCUS022 | Error | A tag in a file whose front matter has no `semantic:` key; during the migration, only files that record their conversion status hold tags (reported once per file) |
| FOCUS023 | Warning | A column tag in a file with no dataset has no dataset qualifier |
| FOCUS024 | Info | `{.link}` after a tag the build links without it (its first occurrence, or a Content Constraints table) |
| FOCUS025 | Warning | `{.link}` after a tag for the entity the file defines; the build links it |
| FOCUS026 | Error | An attribute other than `{.link}` after a tag, or `{.link}` after a value tag |

Codes not listed here were retired during the prototype and are not reused.

## Where the Resolver and the Guidelines Differ

The resolver turns semantic tags into links following [Linking](../../../guidelines/contributors/editorial-guidelines.md#linking) in the Editorial Guidelines. They agree on the main rules: the first occurrence of an entity in each source file links, and in `glossary.md` the first occurrence in each entry links. The resolver also applies the behaviours below, which the Editorial Guidelines do not state, or state differently. Until the guidelines settle them, they are listed here so that reviewers can check tagged content against a stated rule. The follow-up to #2848 for assumptions A-07 and A-17 decides each one. The resolver is then aligned where a decision differs from it, and the item is removed.

Here, a hand-written link is a Markdown link written directly to an entity's anchor (e.g., `[BilledCost](#datamodel.costandusage.billedcost)`), rather than a semantic tag.

* **The file's own entity:** The resolver does not link a reference to the entity a file defines, unless the tag is followed by `{.link}`. Glossary terms and JSON objects are not covered: `glossary.md` defines every term, and a JSON object is defined in its column's file. Linking on First Occurrence has no exception for the defining file. A-17 proposes one.
* **A glossary term in its own entry:** Since glossary terms are not covered by the item above, a tagged term in its own glossary entry links to that entry on its first occurrence there. A-17's exception for an entity's own definition would not link it.
* **The file's own entity in Content Constraints:** The item above takes precedence over the Content Constraints exception, which links all entity references. No Content Constraints table names its own column today.
* **Headings:** A heading cannot contain a semantic tag (Semantic Tags > Formatting), so a heading never makes a link. A hand-written link in a heading still counts as the first occurrence. Linking does not say whether a heading counts. A-17 proposes that headings are never linked and do not count.
* **Code:** References in code spans and code blocks are not resolved and do not count as an occurrence. Linking does not state this. A-17 proposes it.
* **Tables other than Content Constraints:** A hand-written link in these tables does not count as the first occurrence (the approach proposed in #2514 and #2765). No guideline or assumption states this.
* **Allowed values:** A value tag renders as written, without a link. No guideline or assumption states this.
* **Content Constraints:** In Content Constraints tables, the resolver links every reference except glossary terms. The exception links all entity references in Content Constraints sections, and Linking on First Occurrence counts glossary terms as entity references, so the resolver differs in two ways: it does not link glossary terms (no Content Constraints table has a glossary link today), and it applies the exception to tables, not to text elsewhere in the section. A-07 names glossary terms in the exception explicitly.
* **Repeated links:** A tag followed by `{.link}` links wherever it occurs. The conversion writes it on each hand-written link the build would not link, so converted files keep their current links, and a person decides whether each stays when the Kind is reviewed. AGENTS.md exempts functional links using different anchor text from first-occurrence linking; the Editorial Guidelines have no such exception, so Linking does not yet state when a repeated link is allowed.
