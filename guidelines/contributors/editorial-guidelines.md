# Editorial Style Guidelines

The "Editorial Style Guidelines" section ensures consistency and clarity across all documentation. Adhering to these guidelines is crucial for maintaining a unified style, which enhances readability and reduces misinterpretation. By following the specified standards - whether in formatting, linking, or structuring information - we ensure that all documents are professional, clear, and aligned with our editorial principles. Consistent application of these guidelines contributes to high-quality, user-friendly documentation.

## Table of Contents

* [How to Read These Rules](#how-to-read-these-rules)
* [Scope and Governance](#scope-and-governance)
* [Core Editorial Rules](#core-editorial-rules)
  * [Document Structure](#document-structure)
  * [Entity and Glossary References](#entity-and-glossary-references)
  * [Linking](#linking)
  * [Semantic Tags](#semantic-tags)
  * [Wording](#wording)
  * [Punctuation and Characters](#punctuation-and-characters)
  * [Lists](#lists)
  * [Callouts](#callouts)
  * [Example Conventions](#example-conventions)
  * [Code and JSON](#code-and-json)
  * [Tables](#tables)
* [Column Editorial Rules](#column-editorial-rules)
  * [Column Examples](#column-examples)

<!-- * [Supported Features Editorial Rules](#supported-features-editorial-rules) -->
<!-- * [Retired Rule IDs (Optional)](#retired-rule-ids-optional) -->

## How to Read These Rules

## Scope and Governance

<!-- ED-SCP-01 (absorbs ED-REF-05) -->
<!-- adapted from proposal ED-SCP-01; replaces working_draft L9, L11 and L169 -->
* **Normative Requirements:** Authors MUST write and modify normative requirements according to the [Normative Requirements Guidelines](normative-requirements-guidelines.md). For normative requirements, the Normative Requirements Guidelines govern how requirements are built, and this document governs editorial conventions such as their formatting, punctuation, and comparison wording.

<!-- ED-SCP-02 -->
<!-- text from proposal (ED-SCP-02); replaces working_draft note L153 -->
> **Note:** Examples in this document are illustrative and non-normative. They do not define requirements and do not override the rules.

<!-- ED-SCP-03 -->
<!-- working_draft L177, with "These rules" written as "Rules about FOCUS entities" (based on the last sentence of proposal ED-SCP-03) -->
* **Entity Scope:** Rules about FOCUS entities apply to all entities defined in the FOCUS specification (e.g., Columns, Attributes, Datasets, Objects).

> **Note:** These rules are written for Markdown sources under `specification/`. Guideline documents under `guidelines/` follow them where they apply. Known exceptions include the restriction of normative keywords to Requirements sections and the linking rules, whose link targets differ in guideline documents.

<!-- ED-SCP-05 -->
These guidelines can be modified through a Pull Request (PR), which the members must review and agree upon. This process ensures that any changes are thoughtfully considered and maintains the overall integrity of our editorial standards.

## Core Editorial Rules

### Document Structure

<!-- ED-STR-01 -->
* **Consistent Subsection Order:** Sections for the same entity type SHOULD follow a consistent subsection order (e.g., Requirements, Column ID, Display Name, Description, Content Constraints, Version Introduced).

  > **Note:** The subsection order examples in this section are illustrative unless a canonical order is explicitly defined for a specific entity type.

<!-- ED-STR-02 -->
* **Consistent Subsection Titles:** Subsection titles SHOULD match exactly across sections of the same entity type.

<!-- ED-STR-03 (absorbs ED-STR-04, ED-CAL-17) -->
* **Normative Scope:** Normative requirements (those using BCP-14 keywords) MUST appear only in the "Requirements" section.
* **No Normative Leakage:** Normative keywords (MUST, SHOULD, MAY, etc.) MUST NOT be used in any section other than "Requirements".

> **Note:** This restriction applies to normative content within FOCUS specification entities and does not prohibit guideline documents, examples, or editorial instructions from discussing normative terminology or authoring rules.

* **Example** (Markdown, illustrative):

  ```md
   Correct:
    ## Requirements
    ...
    * PricingQuantity MUST be greater than 0.
    
   Incorrect:
    ## Description
    ...
    * PricingQuantity MUST be greater than 0.
  ```

* **Informative Examples:** Examples MUST be considered informative and non-normative, and MUST NOT define requirements.

<!-- ED-STR-05 -->
<!-- ED-STR-05: no working_draft source -->

<!-- ED-STR-06 -->
<!-- ED-STR-06: no working_draft source -->

### Entity and Glossary References

<!-- ED-REF-03 (absorbs ED-REF-01, ED-REF-02) -->
* **Entity ID Formatting:** Entity IDs MUST be formatted without spaces.
* **Entity ID Naming:** Entity IDs MUST match the exact naming conventions used in the schema (e.g., CommitmentDiscountId).

<!-- added: not in proposal; replaces summary table row T2.a (Column & Attribute IDs) -->
* **Entity ID Case:** FOCUS entity IDs use *Pascal case* (e.g., BilledCost, CommitmentDiscountId). See the related attributes in the specification (e.g., FOCUS Column Handling, Custom Column Handling) for further naming requirements.

<!-- ED-REF-04 -->
<!-- added: not in proposal; adapted from proposal ED-REF-04 (scope worded as in ED-REF-13; "or in backticks" and "Code blocks are not affected." dropped, as working_draft has no rule on backticks; left for a follow-up); replaces summary table row T2.b (Column & Attribute IDs) -->
* **Entity IDs as Plain Text:** Entity IDs in prose, list items and table cells MUST NOT be bold or italic.

<!-- ED-REF-06 (absorbs ED-REF-07) -->
<!-- exception to the scope of #2847: exemptions added from the review on PR #2848 (A-08, list proposed by jpradocueva, narrowed to the agreed items); further exemptions are left for A-08 -->
* **Entity Display Name References:** References to FOCUS entities in non-normative content (i.e., outside Requirements sections) MUST use Display Names when available. Entities without a name section, such as object properties and FOCUS-defined keys, have no Display Name.
  * **Exception:** This rule does not apply to ID sections (`Column ID`, `Attribute ID`, `Dataset ID`, `Data Model ID`, `Metadata ID`, `Operating Model Condition ID` and `Object ID`), code and formulas (code blocks and code spans), Content Constraints tables, tables with sample data (e.g., in the appendix), or link targets (anchors).

<!-- ED-REF-08 -->
* **Display Names Formatting:** Display Names SHOULD follow normal text conventions, including spaces between words (e.g., Commitment Discount ID).

<!-- ED-REF-09 (absorbs ED-REF-10) -->
<!-- added: not in proposal; adapted from proposal ED-REF-09 (limited to allowed values of String columns used in a sentence; the rest left for a follow-up); replaces summary table rows T3.a and T3.b (Column Values) and Consistent Formatting (L185) -->
* **Column Values:** An allowed value of a column of data type String MUST be enclosed in straight double quotes when it is used in a sentence (e.g., "Usage", "Tax"), including in list items and table cells, and MUST NOT be bold or italic.

<!-- ED-REF-11 -->
<!-- text from proposal (ED-REF-11); replaces summary table row T5.a (Glossary) -->
* **Glossary Links:** A glossary link MUST use italic link text, in the form `[*term*](#glossary:term)`.

<!-- ED-REF-13 -->
<!-- text from proposal (ED-REF-13); replaces the three worked example lines used as its source (L415, L440, L444) -->
* **Unlinked Glossary Mentions:** A mention of a glossary term that is not linked MUST be italic (`*term*`) when the word is used in the sense its glossary entry defines. This applies in prose, list items and table cells, not in headings, code, entity IDs or column values. A word used in its everyday sense stays plain.

### Linking

<!-- added: not in proposal; link target part of summary table rows T1.b, T2.c, T5.b (sources of ED-LNK-01) -->
* **Entity Link Targets:** When a reference to a FOCUS entity (ID or Display Name) is linked, the link MUST point to the section that defines the entity.
* **Glossary Link Targets:** When a glossary term is linked, the link MUST point to its glossary entry.

<!-- ED-LNK-04 -->
<!-- exception to the scope of #2847: text from review (PR #2848, jpradocueva), scope sentence reworded; documents specification/tests/test_spec_links.py -->
* **Internal Links Resolve:** Every internal link (an `#anchor` or a relative path) MUST resolve to an anchor or a file in the built specification. This rule does not apply to external URLs (e.g., `https://`).

<!-- ED-LNK-01 -->
* **Linking on First Occurrence:** To avoid excessive linking, entity references (including FOCUS entity IDs, display names, and glossary terms) MUST be linked only on their first occurrence within a given source markdown file, except as stated in the exceptions below.

**Exceptions:**

<!-- ED-LNK-02 -->
* In **Content Constraints** sections, all entity references MUST be linked, regardless of prior occurrence in the source markdown file.

<!-- ED-LNK-03 -->
* In the **Glossary** file, entity references MUST be linked only on their first occurrence within each glossary entry, rather than once per source markdown file.

* A [semantic tag](#semantic-tags) MAY be written at every occurrence of an entity reference. First-occurrence linking applies to the links the build resolves semantic tags into, not to the semantic tags themselves, except a semantic tag followed by `{.link}` (see Link Attribute).

### Semantic Tags

A semantic tag is a Markdown link that names the kind of entity a reference means, instead of a location. The build resolves each semantic tag into the links and formatting that these guidelines set out for the reference it stands for: [Linking](#linking) decides which mentions are linked, and [Entity and Glossary References](#entity-and-glossary-references) decides how each kind of reference is formatted (e.g., italics for glossary terms). So a semantic tag can be written at every mention of an entity. Semantic tags apply from FOCUS 1.6.

> **Note:** Semantic tags are resolved only when the specification is built with `make semantic=1`. Without it, a semantic tag is published as written.

A semantic tag has two parts, the Tag Text and the Tag Target:

```text
[<Tag Text>](<Tag Target>)
```

The Tag Text is the link text, which is what readers see. The Tag Target names the entity, in one of three forms:

```text
#<Kind>
#<Kind>:<Explicit ID>
#<Kind>:<Qualifier>.<Explicit ID>
```

| Part | Meaning | Example |
| :--- | :--- | :--- |
| `#` | Begins every Tag Target. | `#col` |
| `<Kind>` | The kind of entity, from the table below. | `col` |
| `<Explicit ID>` | The entity's ID, written when the Tag Text alone does not identify it. For `val`, the Column ID of the column the value belongs to, which is always written. For `term`, the glossary key. | `ResourceType` in `#col:ResourceType` |
| `<Qualifier>` | The scope the Explicit ID is in. For `col` and `val`, a Dataset ID. For `meta`, the Metadata ID of a collection, or nothing for the top level. | `InvoiceDetail` in `#col:InvoiceDetail.BilledCost`, `Recency` in `#meta:Recency.DatasetInstanceId` |

| Kind | Entity | Example |
| :--- | :--- | :--- |
| `col` | Column | `[BilledCost](#col)`, `[resource type](#col:ResourceType)`, `[BilledCost](#col:InvoiceDetail.BilledCost)` |
| `val` | Allowed value of a column | `["Usage"](#val:ChargeCategory)` |
| `ds` | Dataset | `[Cost and Usage](#ds)` |
| `attr` | Attribute | `[NumericFormat](#attr)` |
| `omc` | Operating model condition | `[Includes Tags](#omc)` |
| `obj` | JSON object defined by a column | `[ContractAppliedObject](#obj)` |
| `schema` | JSON schema | `[ContractAppliedObjectSchema](#schema)` |
| `meta` | Metadata field or collection | `[FocusVersion](#meta)`, `[DatasetInstanceId](#meta:Recency.DatasetInstanceId)` |
| `term` | Glossary term | `[charges](#term)`, `[covered](#term:covered-charge)` |

* **Use:** An entity reference MAY be written as a semantic tag, as Conversion Status allows. A reference written in the existing conventions (a hand-written link, italics, or plain text) remains valid, and both MAY appear in the same file.

* **Tag Form:** A semantic tag MUST adhere to the following requirements:
  * A semantic tag MUST have the form `[<Tag Text>](<Tag Target>)`, optionally followed by `{.link}` (see Link Attribute).
  * The Tag Target MUST have one of the three forms above.
  * The Kind MUST be one of the kinds in the table above.
  * The Tag Target MUST identify exactly one entity.

* **Tag Text:** The Tag Text and the Tag Target MUST adhere to the following requirements:
  * The conventions for how an entity reference is worded apply to its Tag Text, at the same level (e.g., whether it uses the entity's ID or Display Name, its capitalization, and its spelling). See [Entity and Glossary References](#entity-and-glossary-references) and the FOCUS Entity Reference Conventions in the [Normative Requirements Guidelines](normative-requirements-guidelines.md#focus-entity-reference-conventions).
  * The conventions for how an entity reference is formatted or linked do not apply to its Tag Text (e.g., italics for glossary terms and linking on first occurrence). The build applies them, and the Tag Text is written as plain text (see Formatting).
  * The Tag Target MUST include an Explicit ID when the Tag Text is not the entity's ID, Display Name, or alias, or, for a glossary term, the term or its plural (e.g., `[resource type](#col:ResourceType)`).
  * The Tag Target MUST NOT include an Explicit ID when the Tag Text alone identifies the same entity.
  * The Tag Text SHOULD NOT name an entity other than the one the Explicit ID identifies.
  * The Tag Text of an entity other than a glossary term SHOULD match the capitalization of the entity's ID or Display Name, unless the Tag Target includes an Explicit ID.
  * The Tag Text of a glossary term SHOULD be lowercase, as in the glossary, except at the start of a sentence.

> **Note:** The Tag Text is the text readers see, so its wording is held to the same editorial standard as the rest of the specification, while its formatting and links come from the build. The build reports some wording conventions for Tag Text: case that differs from the entity's ID, Display Name, or glossary term, a Display Name in a requirement, and a requirement that mixes IDs and Display Names.

* **Datasets:** A column tag in a file under `datasets/<dataset>/` resolves in that dataset. Column tags MUST adhere to the following requirements:
  * A column tag in a file that has a dataset MUST include a Qualifier when the column is not defined in that dataset (e.g., `#col:BillingPeriod.BillingPeriodStatus` in a Cost and Usage column file).
  * A column tag in a file outside `datasets/` MUST include a Qualifier when several datasets define the column, unless the file's front matter sets `dataset:` (e.g., `#col:CostAndUsage.BilledCost`).
  * A column tag in a file with no dataset SHOULD include a Qualifier when only one dataset defines the column.
  * A column tag MUST NOT include a Qualifier that names the file's own dataset.

> **Note:** A file has a dataset when it is under `datasets/<dataset>/` or its front matter sets `dataset:`. In a file with no dataset, the Qualifier shows which dataset a column comes from, and the tag still resolves when another dataset later defines the same column.

* **Values:** A value tag (`val`) MUST adhere to the following requirements:
  * The Tag Text MUST be enclosed in double quotes (e.g., `["Usage"](#val:ChargeCategory)`).
  * The Tag Text MUST be one of the allowed values of the column the Explicit ID identifies.

* **Formatting:** Semantic tags MUST adhere to the following requirements:
  * The Tag Text MUST NOT contain emphasis.
  * A heading MUST NOT contain a semantic tag.

> **Note:** The build applies italics to glossary terms, so the Tag Text of a glossary term is written without them. Heading text sets the heading's anchor and its table of contents entry, and the registry reads some entity names from headings, so headings stay plain text (see Header Syntax in the [MarkdownPP Guidelines](markdownpp-guidelines.md#header-syntax)).

* **Link Attribute:** A semantic tag MAY be followed by `{.link}` to keep a link the build would not otherwise make (e.g., `[BilledCost](#col){.link}`). The attribute MUST adhere to the following requirements:
  * `{.link}` MUST be the only attribute written after a semantic tag.
  * A value tag (`val`) MUST NOT be followed by `{.link}`.
  * `{.link}` SHOULD NOT follow a semantic tag that the build links without it (e.g., the first occurrence in a file, or a reference in a Content Constraints table).
  * `{.link}` SHOULD NOT follow a semantic tag for the entity the file defines.

> **Note:** The build links a semantic tag followed by `{.link}` wherever it occurs, and counts it as an occurrence for first-occurrence linking. During the migration, the conversion writes `{.link}` on each hand-written link (a Markdown link written directly to an entity's anchor) that the build would not link, so a converted file keeps the links it has today. A person decides whether each one stays when the Kind is reviewed. [Linking](#linking) does not yet state when a reference that is not the first occurrence is linked.

* **Conversion Status:** During the migration to semantic tags, the `semantic:` front matter records the tag kinds a file has been converted for, and MUST adhere to the following requirements:
  * A file that contains a semantic tag MUST contain `semantic:` front matter.
  * Each key MUST be a Kind.
  * Each value MUST be `mechanical` or `reviewed`.
  * In a file that lists a Kind as `reviewed`, each reference of that Kind MUST be a semantic tag.

> **Note:** `mechanical` means the conversion tool converted the Kind. `reviewed` means a person has also decided every reference the tool left. Today the build checks `reviewed` only for `col`, by reporting an untagged ColumnId; the checks for the other Kinds are added during the migration. The `semantic:` key and these requirements are temporary, and are revised when the whole specification is converted.

```yaml
---
semantic:
  col: mechanical
  term: reviewed
---
```

* **Front Matter:** A source file MAY start with YAML front matter, which SHOULD adhere to the following requirements:
  * The front matter SHOULD contain only the keys `dataset:`, `semantic:`, and `aliases:`.
  * A `dataset:` value MUST be a Dataset ID.
  * A file under `datasets/` SHOULD NOT contain `dataset:`.
  * An `aliases:` entry SHOULD be a name the specification uses in several places. A name used once SHOULD be written with an Explicit ID instead (e.g., `[covered](#term:covered-charge)`).

> **Note:** The build removes front matter, so readers never see it. `dataset:` sets the dataset that unqualified column tags resolve in, for a file outside `datasets/`. `aliases:` lists other names that resolve to the entity a file defines (e.g., `aliases: [invoice issuer name]`). In `glossary.md`, which defines many entities, `aliases:` instead maps each glossary key to the list of its aliases:

```yaml
---
aliases:
  covered-charge: [covered]
  charge: [charged item]
---
```

The tools and their checks are in `specification/tools/semantic/`.

### Wording

To ensure consistent language when describing relationships and evaluations between values, normative requirements and standard prose MUST use the following terminology:

<!-- ED-WRD-01 -->
* **Numeric Values:** Use "equal" or "be equal to" when comparing numeric values, costs, quantities, or mathematical sums (e.g., `ContractedCost MUST be equal to BilledCost`). Do not use "match".

<!-- ED-WRD-02 -->
* **Identifiers and Strings:** Use "match" when comparing strings, IDs, or names (e.g., `HostProviderName MUST match ServiceProviderName`). Do not use "equal".

<!-- ED-WRD-03 -->
* **State and Conditions:** Use forms of the verb "to be" (e.g., "is", "are", "be") when evaluating if a column contains a specific value or state (e.g., `when ChargeCategory is "Purchase"` or `ChargeCategory MAY be "Usage"`). Do not use "equals" or "equal", **except** when evaluating inequalities (e.g., "greater than or equal to").

<!-- ED-WRD-04 -->
* **Inequalities:** When expressing range or directional limits, the standard phrases "greater than or equal to" and "less than or equal to" MUST be used, even for non-numeric data types like timestamps or dates (e.g., `BillingPeriodLastUpdated MUST be greater than or equal to BillingPeriodCreated`).

<!-- ED-WRD-05 -->
* **Semantic Comparisons:** When comparing concepts, formats, or values that share the same meaning but may not be strictly identical strings, use "equivalent" or "semantically equivalent" (e.g., `PricingUnit MUST be semantically equivalent to the corresponding pricing measurement unit...`). Do not use "equal".

> **Note:** Validation of comparison terminology may require contextual understanding of value types, identifiers, semantic equivalence, or domain-specific meaning and may not always be suitable for deterministic editorial validation.

<!-- ED-WRD-06 -->
* **Spelling Out Numbers:** In standard prose, numbers zero through nine MUST be spelled out as words (e.g., "one", "two", "nine"), while numbers 10 and above MUST be written as numerals (e.g., "10", "42").
  * **Exception:** This rule DOES NOT apply to technical values, mathematical formulas, JSON examples, or explicit column constraints (e.g., write `BilledCost MUST be 0`, not `BilledCost MUST be zero`).

<!-- ED-WRD-07 -->
* **Currency and Dollar Signs:** The `$` symbol SHOULD be used for currency values in prose and tables. For build-pipeline behavior and troubleshooting related to dollar-sign parsing, see [MarkdownPP Guidelines](markdownpp-guidelines.md#currency-and-dollar-sign-handling).

### Punctuation and Characters

<!-- ED-PUN-01 -->
* **Sentence Spacing:** Sentences within paragraphs MUST be delineated with a single space.

<!-- ED-PUN-02 -->
* **Semicolons in Nested Lists:** When a comma-separated list contains one or more items with internal commas, semicolons MUST be used to separate the top-level list items to prevent ambiguity about item boundaries. See [Merriam-Webster's guide to semicolons](https://www.merriam-webster.com/grammar/a-guide-to-using-semicolons) for further reference.
  * **Example** (prose, illustrative):
    * Incorrect: `The columns foster data integrity, interoperability, and consistency, improve data analysis and reporting, and support reliable decision-making.`
    * Correct: `The columns foster data integrity, interoperability, and consistency; improve data analysis and reporting; and support reliable decision-making.`

<!-- ED-PUN-03, ED-PUN-04, ED-PUN-05 -->
* **Dash Formatting:**
  * An unspaced hyphen (`-`) MUST be used for compound words (e.g., `cost-only`) and ranges (e.g., `2024-2025`).
  * A spaced hyphen (` - `) MUST be used to set off parenthetical phrases (e.g., `The metric - BilledCost - is required.`).
  * HTML entities and special unicode dash characters SHOULD NOT be used.

<!-- ED-PUN-06 -->
<!-- ED-PUN-06: no working_draft source -->

### Lists

<!-- ED-LST-01 -->
* **Unordered List Style:** All unordered lists in Markdown MUST use asterisks (`*`) rather than dashes (`-`) or plus signs (`+`). This maintains visual consistency across the specification and aligns with our automated linting standards.

<!-- ED-LST-02 (absorbs ED-LST-04, ED-LST-05) -->
* **Indentation Levels:** Nested bullet points MUST be indented using two spaces per level.
* **No Skipped Levels:** Nested bullets points MUST NOT skip indentation levels.
* **Consistent Indentation:** All bullet points within the same list MUST use consistent indentation.
* **Example** (Markdown, illustrative):

  ```md
  * ... MUST be null when ChargeCategory is "Tax".
  * ... MUST be null when ChargeCategory is "Adjustment".
  ```

<!-- ED-LST-03 -->
* **Indentation Usage:** A nested indentation level MUST only be introduced when a parent bullet defines a composite (grouping) requirement, typically ending with a colon (:).
* **Example** (illustrative):

    ```md
    ... MUST adhere to the following requirements:

    * ... MUST be of type JSON ...
    * ... MUST adhere to the following nullability requirements:
      * ... SHOULD NOT be null when ...
      * ... MUST be null when ...
      * ... MUST adhere to the following ...
        * ... MUST be of type ...
    ```

<!-- ED-LST-08 -->
* **Bullet Usage in Notes:** When using bullets inside a note, the bullets MUST follow standard bullet formatting rules defined in this document.
* **Bullet Usage in Exceptions:** When using bullets inside an exception, the bullets MUST follow standard bullet formatting rules defined in this document.

### Callouts

#### Notes

<!-- ED-CAL-01 -->
* **Permitted in Non-Normative Content Only:** Notes MUST NOT appear in Requirements sections. Notes MAY appear in non-normative sections of the specification and in guidelines documents.

<!-- ED-CAL-02 -->
* **Blockquote Format:** Notes MUST be expressed using Markdown blockquote syntax (`>`). This creates a consistent, parseable container and allows downstream tooling to control visual presentation in HTML and PDF outputs.
* **Blockquote Usage:** Blockquotes MUST NOT be used for anything other than notes.

<!-- ED-CAL-03 (absorbs ED-CAL-04) -->
* **Note Label:** Notes MUST begin with the label `**Note:**`, `**Notes:**`, or `**Preview:**` (the term `Note`, `Notes`, or `Preview`, followed by a colon, in bold). The `**Preview:**` label is used only for notes that mark preview content (see [Preview Process](spec-change-guidelines.md#preview-process)). Variants such as `Important Note`, `Warning`, or similar terms MUST NOT be used.

<!-- ED-CAL-05 -->
* **Non-Normative Content:** Notes MUST be informative and non-normative. They MUST NOT contain normative keywords (e.g., MUST, SHOULD, MAY).

  > **Note:** This restriction applies to informative notes within specification content and does not prohibit guideline documents or explanatory examples from discussing normative keywords.

<!-- ED-CAL-06 -->
* **Single-Line Notes:** A note containing a single statement MUST be written as a single blockquote line.

* **Example** (Markdown, illustrative):

  ```md
  > **Note:** This is a single-line note.
  ```

<!-- ED-CAL-07 -->
* **Multi-Line Notes:** A note spanning multiple lines MUST repeat the blockquote prefix (`>`) on each line. A blank blockquote line (`>`) MUST separate the label from the bullet list.

* **Example** (Markdown, illustrative):

  ```md
  > **Notes:**
  >
  > * This is the first note.
  > * This is the second note, which provides additional information.
  ```

<!-- ED-CAL-08 -->
* **Multiple Notes:** When multiple notes are present in the same context, they SHOULD be grouped within a single blockquote and expressed as bullet points.

#### Status Notes

<!-- ED-CAL-21 -->
* **Informative Status Note:** Each of the following files MUST include an informative, non-normative status note directly below its first heading:
  * `specification/overview.md`
  * `specification/supported_features/supported_features_overview.md`
  * `specification/appendix/appendix_overview.md`

<!-- ED-CAL-22 -->
* **Informative Status Note Scope:**
  * Each note MUST refer only to the section identified by that heading (e.g., "The Appendix").
  * The note MUST NOT be placed under the subheadings of that heading, including a heading originating from a nested file.
  * The Conventions section in `specification/overview.md` MUST identify the same headings and exceptions as the corresponding notes, and SHOULD link to each of those headings.
* **Example** (Markdown, illustrative):

  ```md
  > **Note:** The Appendix, except the Rounding Variance Tolerance appendix entry, is informative and non-normative. It does not define requirements.
  ```

#### Exceptions

<!-- ED-CAL-09 -->
* **Where Exceptions Appear:** Exception callouts MAY be used only in guideline documents and in non-normative explanation. If a condition represents a normative constraint, authors MUST express it explicitly using structured requirement patterns (e.g., "when", "unless") instead.

<!-- ED-CAL-10 -->
* **No Blockquote Usage:** Exceptions MUST NOT be expressed using blockquote syntax (which is strictly reserved for Notes).
* **No Header Usage:** Exceptions MUST NOT use Markdown headers (e.g., `#### Exceptions`).

<!-- ED-CAL-11 (absorbs ED-CAL-12) -->
* **Exception Label:** Exceptions MUST begin with the inline label `**Exception[ for <Topic>]:**` or `**Exceptions[ for <Topic>]:**` (the term `Exception` or `Exceptions`, with or without a semantic qualifier `for <Topic>`, followed by a colon, formatted in bold).
  * A semantic qualifier SHOULD be included in Normative Requirements Guidelines to support cross-referencing and automated processing.
  * A semantic qualifier MAY be included in other guidelines.
  * When used, semantic qualifiers SHOULD be applied consistently throughout the document.
* **Consistent Terminology:** Only the term `Exception` or `Exceptions` MUST be used. Variants such as `Special Case`, `Caveat`, or similar terms MUST NOT be used.

<!-- ED-CAL-13 -->
* **Structural Relationship and Placement:** Exceptions MUST be clearly associated with the content they modify and SHOULD be placed immediately after it.

<!-- ED-CAL-14 -->
* **Single-Line Exceptions:** An exception containing a single statement MUST be written as plain text on the same line as the label.
* **Multi-Line Exceptions:** An exception spanning multiple statements MUST be expressed as a bullet list. A blank line MUST separate the label from the bullet list.
* **Example** (Markdown, illustrative):

  ```md
  **Exception:** This is a single-line exception.
  ```

* **Example** (Markdown, illustrative):

  ```md
  **Exceptions:**

  * This rule does not apply when ChargeCategory is "Adjustment".
  * This rule does not apply when ChargeCategory is "Tax".
  ```

### Example Conventions

<!-- ED-CAL-15 -->
* **Valid Examples:** Examples MUST reflect valid combinations of values defined in the specification.
  > **Note:** Validation of example correctness may require schema, glossary, or domain-specific review beyond editorial validation.

<!-- ED-CAL-16 -->
* **No New Terminology:** Examples MUST NOT introduce terminology that is not defined in the specification.
  > **Note:** Validation of terminology consistency may require comparison against the approved glossary and specification entity definitions.

<!-- ED-CAL-20 -->
* **Brand-Free Identifiers:** Resource, host, and pod-level identifiers in appendix examples MUST use neutral, brand-free labels (e.g., `host-prod-07`, `pod-orders-01`) rather than labels derived from fictitious customer or data generator names, so that an identifier does not read as an additional, unintended entity in the example.

### Code and JSON

<!-- ED-COD-01 -->
<!-- text from proposal (ED-COD-01); replaces summary table row T7.a (Key-Value Format) and its JSON sample (L130-136) -->
* **Fenced Code Blocks:** A code or JSON block MUST be a fenced code block with a language tag (e.g., `json` or `sql`). Inline code spans are not affected.

<!-- ED-COD-02 (absorbs ED-COD-03) -->
<!-- exception to the scope of #2847: text from review (PR #2848, jpradocueva), reworded by ijurica; replaces working_draft L264; aligned with specification/tests/test_json_blocks.py -->
* **Valid JSON:** Every block fenced as `json` MUST parse as JSON.
* **JSON Quotation Marks:** JSON keys MUST use double quotation marks.

<!-- ED-COD-04 -->
* **Consistent Structure:** JSON examples SHOULD follow consistent formatting and indentation.

<!-- ED-COD-05 -->
<!-- ED-COD-05: no working_draft source -->
* **Valid SQL:** Every block fenced as `sql` in `datasets/` and `supported_features/` MUST be valid SQL, and its column references MUST be FOCUS Column IDs, custom columns (`x_` prefix) or names defined in the query (e.g., column aliases, CTE names, table aliases).

### Tables

<!-- ED-TBL-01 -->
<!-- text and example from proposal (ED-TBL-01); replaces summary table row T8.a (Tables), the note (L149) and the working_draft example (L460-525) -->
* **Markdown or HTML:** Tables MUST be written in Markdown. An HTML table MAY be used only when the table needs merged rows or columns, embedded images or multi-line cell content, or another layout that reviewers agree Markdown cannot express reliably.

* **Example** (HTML, illustrative):

```html
<table>
  <tr>
    <th colspan="2">Heading 1</th>
    <th>Heading 2</th>
  </tr>
  <tr>
    <td>Cell 1</td>
    <td>Cell 2</td>
    <td rowspan="2">Cell 3</td>
  </tr>
  <tr>
    <td colspan="2">Cell 4</td>
  </tr>
</table>
```

<!-- ED-TBL-02 -->
* **Markdown Table Spacing:** For this rule, a table's width is measured in the Markdown source as if padded, with every column as wide as its longest cell or three characters, whichever is greater, and exactly one space between each pipe and the cell content.
  * When the width is less than 120 characters, the table SHOULD be padded so that the pipes align vertically in all rows.
  * When the width is 120 characters or more, the table SHOULD use exactly one space between each pipe and the cell content, without additional padding.

## Column Editorial Rules

### Column Examples

#### Pricing Quantity

<!-- adapted from proposal (Column Examples link); replaces working_draft note L300 (ED-SCP-04) -->
> **Note:** This example is an illustrative copy of [Pricing Quantity](../../specification/datasets/cost_and_usage/columns/pricingquantity.md). The column file is the source of truth, and this copy may not reflect its latest version.

<!-- added: not in proposal; copy of specification/datasets/cost_and_usage/columns/pricingquantity.md at e9cdcc7; replaces the working_draft worked example (L413-452) -->
```markdown
# Pricing Quantity

The Pricing Quantity represents the volume of a given [*SKU*](#glossary:sku) associated with a [*resource*](#glossary:resource) or [*service*](#glossary:service) used or purchased, based on the [Pricing Unit](#datamodel.costandusage.pricingunit). Distinct from [Consumed Quantity](#datamodel.costandusage.consumedquantity) (complementary to [Consumed Unit](#datamodel.costandusage.consumedunit)), it focuses on pricing and cost, not *resource* and *service* consumption.

## Requirements

PricingQuantity MUST adhere to the following requirements:

* PricingQuantity MUST be of type Decimal.
* PricingQuantity MUST conform to [NumericFormat](#attributes.numericformat) requirements.
* PricingQuantity MUST adhere to the following nullability requirements:
  * PricingQuantity MUST be null when [SkuPriceId](#datamodel.costandusage.skupriceid) is null.
  * PricingQuantity MUST be null when [ChargeCategory](#datamodel.costandusage.chargecategory) is "Tax".
  * PricingQuantity MUST NOT be null when ChargeCategory is "Usage" or "Purchase" and [ChargeClass](#datamodel.costandusage.chargeclass) is not "Correction".
  * PricingQuantity MAY be null in all other cases.

## Usability Constraints

**Aggregation:** When aggregating Pricing Quantity per [SKU ID](#datamodel.costandusage.skuid) for a SKU that includes both [*covering charges*](#glossary:covering-charge) and their [*covered charges*](#glossary:covered-charge), exclude one or the other, based on the specific use case, to avoid double counting. The appropriate set to exclude depends on the relevant cost basis for the use case. Exclude *covered charges* when aggregating on a billed basis, or *covering charges* when aggregating on an accrual basis.

## Column ID

PricingQuantity

## Display Name

Pricing Quantity

## Description

The volume of a given *SKU* associated with a *resource* or *service* used or purchased, based on the Pricing Unit.

## Content Constraints

| Constraint                 | Value                                       |
| :------------------------- | :------------------------------------------ |
| Dataset                    | [Cost and Usage](#datamodel.costandusage)   |
| Operating model conditions | Not applicable                              |
| Column type                | Metric                                      |
| Feature level              | Mandatory                                   |
| Allows nulls               | True                                        |
| Data type                  | Decimal                                     |
| Value format               | [Numeric Format](#attributes.numericformat) |
| Number range               | Any valid decimal value                     |

## Version Introduced

1.0-preview
```

<!-- ## Supported Features Editorial Rules -->

<!-- ## Retired Rule IDs (Optional) -->
