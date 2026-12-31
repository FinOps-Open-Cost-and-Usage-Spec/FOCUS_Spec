# Editorial Style Guidelines

The "Editorial Style Guidelines" section ensures consistency and clarity across all documentation. Adhering to these guidelines is crucial for maintaining a unified style, which enhances readability and reduces misinterpretation. By following the specified standards - whether in formatting, linking, or structuring information - we ensure that all documents are professional, clear, and aligned with our editorial principles. Consistent application of these guidelines contributes to high-quality, user-friendly documentation.

## Table of Contents

* [How to Read These Rules](#how-to-read-these-rules)
* [Scope and Governance](#scope-and-governance)
* [Core Editorial Rules](#core-editorial-rules)
  * [Document Structure](#document-structure)
  * [Entity References](#entity-references)
  * [Linking](#linking)
  * [Wording](#wording)
  * [Punctuation and Characters](#punctuation-and-characters)
  * [Lists](#lists)
  * [Callouts](#callouts)
  * [Example Conventions](#example-conventions)
  * [Code and JSON](#code-and-json)
  * [Tables](#tables)
* [Column Editorial Rules](#column-editorial-rules)
  * [Column Examples](#column-examples)
* [Retired Rule IDs](#retired-rule-ids)

## How to Read These Rules

Each rule has a stable ID, a short name and a lint verdict, followed by the rule text. The keywords MUST, MUST NOT, SHOULD, SHOULD NOT and MAY are used as described in BCP 14.

Rule IDs have the form ED-CATEGORY-NN (for example, ED-LNK-01). An ID is never reused. Retired IDs are listed in [Retired Rule IDs](#retired-rule-ids).

The lint verdict says how a rule is checked:

* **Existing:** the build enforces the rule today, through the Markdown linter or a test in `specification/tests/` (the lint rule or test is named). "Existing (partial)" means the check covers only part of the rule; the rest is named.
* **Custom:** a custom lint rule can enforce the rule reliably.
* **Heuristic:** a lint rule can flag likely violations; a reviewer confirms them.
* **Review:** the rule needs human or AI judgment.
* **n/a:** the rule describes scope or process and is not checked in files.

The table lists every rule by lint verdict. For Existing rules, the lint rule or test is shown in parentheses.

| Lint verdict | How the rule is checked | Count | Rules |
| ------------ | ----------------------- | ----- | ----- |
| Existing | Enforced by the build today | 12 | ED-STR-05 (MD991), ED-STR-06 (MD024), ED-LNK-04 (`test_spec_links.py`), ED-PUN-05 (MD990, once extended to em dashes), ED-PUN-06 (MD990), ED-LST-01 (MD004), ED-LST-02 (MD005 and MD007), ED-LST-08 (MD004, MD005 and MD007 inside callouts), ED-CAL-08 (MD028 in part), ED-COD-01 (MD040, MD046 and MD048), ED-COD-02 (partial, `test_json_blocks.py`), ED-COD-05 (`test_sql_blocks.py`) |
| Custom | New custom lint rule (fails the build) | 25 | ED-STR-01, ED-STR-02, ED-STR-03, ED-REF-03, ED-REF-04, ED-REF-08, ED-REF-11, ED-LNK-01, ED-LNK-02, ED-LNK-03, ED-PUN-01, ED-LST-03, ED-CAL-01, ED-CAL-02, ED-CAL-03, ED-CAL-05, ED-CAL-06, ED-CAL-07, ED-CAL-09, ED-CAL-10, ED-CAL-11, ED-CAL-14, ED-CAL-21, ED-COD-04, ED-TBL-02 |
| Heuristic | Lint warning; a reviewer confirms | 14 | ED-REF-06, ED-REF-09, ED-REF-13, ED-WRD-01, ED-WRD-02, ED-WRD-03, ED-WRD-04, ED-WRD-05, ED-WRD-06, ED-WRD-07, ED-PUN-04, ED-CAL-16, ED-CAL-20, ED-TBL-01 |
| Review | Human or AI reviewer | 6 | ED-SCP-01, ED-PUN-02, ED-PUN-03, ED-CAL-13, ED-CAL-15, ED-CAL-22 |
| n/a | Not checked in files | 3 | ED-SCP-02, ED-SCP-03, ED-SCP-05 |
| **Total** | | **60** | |

## Scope and Governance

* **ED-SCP-01 Normative Requirements** (Lint: Review): Authors MUST write and modify normative requirements according to the [Normative Requirements Guidelines](normative-requirements-guidelines.md). For normative requirements, the Normative Requirements Guidelines govern how requirements are built, and this document governs editorial conventions such as their formatting, punctuation, and comparison wording.
* **ED-SCP-02 Illustrative Examples** (Lint: n/a): Examples in this document are illustrative and non-normative. They do not define requirements and do not override the rules.
* **ED-SCP-03 Applicability** (Lint: n/a): These rules are written for Markdown sources under `specification/`. Guideline documents under `guidelines/` follow them where they apply. Known exceptions include ED-STR-03 and the linking rules (ED-LNK-01 to ED-LNK-04), whose link targets differ in guideline documents. Rules about entities apply to every entity the specification defines (for example, datasets, columns, attributes and objects).
* **ED-SCP-05 Changes to These Guidelines** (Lint: n/a): These guidelines change only through a pull request that the members review and agree on.

## Core Editorial Rules

These rules apply to every area of the specification. An exception to a core rule is stated in the rule or directly after it.

### Document Structure

* **ED-STR-01 Subsection Order** (Lint: Custom): Entity definition files MUST use the following subsection order:
  * A column file MUST start with `Requirements` and MUST end with `Column ID`, `Display Name`, `Description`, `Content Constraints` and `Version Introduced`, in that order.
  * An attribute file MAY start with `Overview`, MUST then have `Requirements`, and MUST end with `Attribute ID`, `Attribute Name`, `Description` and `Version Introduced`, in that order.
  * Other sections (for example, `Allowed Values`, `Usability Constraints`, `Implementation Guidance` or `Examples`) MAY appear between `Requirements` and the fixed ending.
* **ED-STR-02 Subsection Titles** (Lint: Custom): The fixed subsections MUST use exactly the titles listed in ED-STR-01.
* **ED-STR-03 Normative Keywords Only in Requirements** (Lint: Custom): In specification files, BCP 14 keywords in uppercase MUST appear only in Requirements sections. A Requirements section is a heading whose text, ignoring `<!--SkipTOC-->`, is exactly "Requirements" or "Object Requirements", together with everything under it until the next heading of the same or a higher level. This rule does not yet apply to `specification/metadata/`. Examples are informative and MUST NOT define requirements, with or without a BCP 14 keyword. A keyword inside a code block or code span is a mention, not a use. Guideline documents may discuss keywords (see ED-SCP-03).
* **ED-STR-05 Title Case Headings** (Lint: Existing, MD991): Headings MUST use title case.
* **ED-STR-06 Unique Sibling Headings** (Lint: Existing, MD024): Headings at the same level under the same parent MUST NOT repeat.

Example (illustrative):

```md
✔ Correct:
## Requirements

* PricingQuantity MUST be greater than 0.

✘ Incorrect:
## Description

* PricingQuantity MUST be greater than 0.
```

### Entity References

* **ED-REF-03 Entity IDs** (Lint: Custom): An Entity ID MUST be written exactly as defined in the section that defines it (for example, `Column ID`, `Attribute ID`, `Dataset ID`, `Object ID`, `Metadata ID` or `Operating Model Condition ID`), including letter case (for example, CommitmentDiscountId or SkuPriceId). An entity with no ID section, such as an object property, MUST be written exactly as its key is defined. An Entity ID MUST NOT change for grammatical number (for example, not "BillingAccountTypes").
* **ED-REF-04 Entity IDs as Plain Text** (Lint: Custom): Entity IDs in prose MUST NOT be bold, italic or in backticks. Code blocks are not affected.
* **ED-REF-06 Display Names in Non-Normative Prose** (Lint: Heuristic): Non-normative prose MUST refer to an entity by its Display Name when the entity has one. This rule does not apply to Requirements sections (ED-STR-03), sections that define an ID, Content Constraints tables or code.
* **ED-REF-08 Display Name Spelling** (Lint: Custom): A Display Name MUST be written exactly as defined in the entity's name section: `Display Name`, `Attribute Name`, `Metadata Name` or `Object Display Name` (for example, Commitment Discount ID).
* **ED-REF-09 Column Values** (Lint: Heuristic): A string value of a column, whether an allowed value or a sample value, MUST be enclosed in straight double quotes (for example, "Usage" or "GB-Hours"). Numeric, boolean and null values MUST be written without quotes (for example, 0, true or null). Column values MUST NOT be bold, italic or in backticks. This rule does not apply to code, or to a table cell that holds only a value.
* **ED-REF-11 Glossary Links** (Lint: Custom): A glossary link MUST use italic link text, in the form `[*term*](#glossary:term)`.
* **ED-REF-13 Unlinked Glossary Mentions** (Lint: Heuristic): A mention of a glossary term that is not linked MUST be italic (`*term*`) when the word is used in the sense its glossary entry defines. This applies in prose, list items and table cells, not in headings, code, entity IDs or column values. A word used in its everyday sense stays plain.

Example (Markdown, illustrative):

```md
The Pricing Quantity represents the volume of a given [*SKU*](#glossary:sku)
used or purchased, based on the [Pricing Unit](#datamodel.costandusage.pricingunit).
Each SKU ...

* PricingQuantity MUST be null when [ChargeCategory](#datamodel.costandusage.chargecategory) is "Tax".
```

### Linking

* **ED-LNK-01 Link on First Occurrence** (Lint: Custom): In each source Markdown file, the first occurrence of an entity reference or glossary term MUST be linked, and later occurrences MUST NOT be linked, except as stated in ED-LNK-02 and ED-LNK-03. An entity's ID and its Display Name count as the same reference. An entity MUST NOT be linked in its own definition file. Headings and code MUST NOT contain entity links and do not count as the first occurrence.
* **ED-LNK-02 Content Constraints** (Lint: Custom): In Content Constraints sections, every entity reference and glossary term MUST be linked, even if it was linked earlier in the file.
* **ED-LNK-03 Glossary File** (Lint: Custom): In the glossary file, an entity reference or glossary term MUST be linked on its first occurrence in each glossary entry, rather than once per file.
* **ED-LNK-04 Internal Links Resolve** (Lint: Existing, `test_spec_links.py`): Every internal link (an `#anchor` or a relative path) MUST resolve to an anchor or a file in the built specification. This rule does not apply to external URLs (for example, `https://`).

### Wording

The comparison rules (ED-WRD-01 to ED-WRD-05) apply to normative requirements and to prose.

* **ED-WRD-01 Numeric Comparisons** (Lint: Heuristic): Use "be equal to" when comparing numeric values (for example, "ContractedCost MUST be equal to BilledCost"). Do not use "equal" or "equals" as verbs, or "match". When a column is compared with a literal value, see ED-WRD-03.
* **ED-WRD-02 String and ID Comparisons** (Lint: Heuristic): Use "match" when comparing strings, IDs or names with each other (for example, "HostProviderName MUST match ServiceProviderName"). Do not use "equal".
* **ED-WRD-03 State and Literal Values** (Lint: Heuristic): Use "is" or "be" when a column is compared with a literal value or state, numeric or string (for example, `when ChargeCategory is "Purchase"` or `BilledCost MUST be 0`). Do not use "equals", except in the phrases of ED-WRD-04.
* **ED-WRD-04 Inequalities** (Lint: Heuristic): Use "greater than or equal to" and "less than or equal to" for limits on a value, including dates and timestamps (for example, "BillingPeriodLastUpdated MUST be greater than or equal to BillingPeriodCreated"). For these limits, do not use "at least", "no more than", "no less than" or symbols such as `>=`. This rule does not apply to counts of items (for example, "at least one object"), to uses that state no numeric limit, or to code.
* **ED-WRD-05 Equivalence** (Lint: Heuristic): Use "be equivalent to" when comparing things that have the same meaning but need not be the same string (for example, "1 Year" is equivalent to "12 Months"). Do not use "semantically equal", "semantically equivalent" or "equal". This rule does not cover "equivalent" used for a corresponding item or a converted amount (for example, "the PricingCurrency-denominated equivalent").
* **ED-WRD-06 Numbers** (Lint: Heuristic): In prose, numbers zero to nine MUST be written as words, and numbers 10 and above as numerals. Numerals MUST also be used for numbers with a unit, a percent sign or a currency; versions and section numbers; values in requirements, tables and code; and any number in a sentence that already uses a numeral of 10 or more.
* **ED-WRD-07 Currency** (Lint: Heuristic): In explanatory text, including table descriptions, US dollar amounts MUST use `$` directly before the number (for example, $100.00); `$` always means USD. Amounts in other currencies MUST use the ISO 4217 code and a space before the number (for example, EUR 100.00). A column value MUST follow its column's format, with no currency symbol or code. "USD" remains allowed as a column value or code. For build behavior with dollar signs, see the [MarkdownPP Guidelines](markdownpp-guidelines.md#currency-and-dollar-sign-handling).

### Punctuation and Characters

* **ED-PUN-01 Sentence Spacing** (Lint: Custom): Sentences MUST be separated by a single space.
* **ED-PUN-02 Semicolons in Lists with Internal Commas** (Lint: Review): When a list in a sentence contains an item with an internal comma, semicolons MUST separate the items.
* **ED-PUN-03 Hyphens in Compounds and Ranges** (Lint: Review): An unspaced hyphen (`-`) MUST be used in compound words (for example, cost-only) and ranges (for example, 2024-2025), because en and em dashes are not used (ED-PUN-05).
* **ED-PUN-04 Hyphens Around Parenthetical Phrases** (Lint: Heuristic): A spaced hyphen (` - `) MUST be used to set off a parenthetical phrase (for example, "The metric - Billed Cost - is required.").
* **ED-PUN-05 No Dash Characters** (Lint: Existing, MD990, once extended to em dashes): En dashes, em dashes and HTML dash entities MUST NOT be used. Use a hyphen instead (ED-PUN-03, ED-PUN-04).
* **ED-PUN-06 Straight Quotes and Periods** (Lint: Existing, MD990): Use straight quotes (`"` and `'`) and three periods (`...`). Smart quotes and the ellipsis character MUST NOT be used.

Example (prose, illustrative):

```text
Incorrect: 
 The columns foster data integrity, interoperability, and consistency, improve data analysis and reporting, and support reliable decision-making.

Correct: 
 The columns foster data integrity, interoperability, and consistency; improve data analysis and reporting; and support reliable decision-making.
```

### Lists

* **ED-LST-01 Bullet Marker** (Lint: Existing, MD004): Unordered lists MUST use asterisks (`*`), not dashes or plus signs.
* **ED-LST-02 Indentation** (Lint: Existing, MD005 and MD007): Nested list items MUST be indented two spaces per level, MUST NOT skip a level, and MUST use the same indentation throughout a list.
* **ED-LST-03 Parent Bullets** (Lint: Custom): A bullet that has nested items MUST end with a colon. When to nest requirements is defined in the Normative Requirements Guidelines ([Composite Requirements](normative-requirements-guidelines.md#composite-requirements)).
* **ED-LST-08 Lists Inside Callouts** (Lint: Existing): These list rules also apply inside notes and exceptions.

Structural anchors and introductory phrases for normative lists are defined in the Normative Requirements Guidelines ([Structural Anchor](normative-requirements-guidelines.md#structural-anchor)).

Example (Markdown, illustrative):

```md
PricingQuantity MUST adhere to the following requirements:

* PricingQuantity MUST be of type Decimal.
* PricingQuantity MUST adhere to the following nullability requirements:
  * PricingQuantity MUST be null when ChargeCategory is "Tax".
  * PricingQuantity MAY be null in all other cases.
```

### Callouts

#### Notes

* **ED-CAL-01 Where Notes Appear** (Lint: Custom): Notes MUST NOT appear in Requirements sections. Notes MAY appear in non-normative sections and in guideline documents.
* **ED-CAL-02 Blockquotes for Notes Only** (Lint: Custom): Notes MUST use blockquote syntax (`>`). Blockquotes MUST NOT be used for anything other than notes.
* **ED-CAL-03 Note Label** (Lint: Custom): A note MUST begin with `**Note:**` for one item, `**Notes:**` for a bullet list, or `**Preview:**` only to mark preview content (see [Preview Process](spec-change-guidelines.md#preview-process)). No other label (for example, "Important Note" or "Warning") is allowed.
* **ED-CAL-05 No Normative Keywords in Notes** (Lint: Custom): Notes are non-normative. A note MUST NOT state a requirement with a BCP 14 keyword. A note in a guideline document may mention a keyword as a word, in code or in quotes.
* **ED-CAL-06 Single-Item Notes** (Lint: Custom): A note with one item MUST be one blockquote paragraph after the label. The paragraph may contain more than one sentence.
* **ED-CAL-07 Multi-Item Notes** (Lint: Custom): A note with several items MUST repeat the blockquote prefix (`>`) on each line. A blank blockquote line (`>`) MUST separate the label from the bullet list.
* **ED-CAL-08 Grouped Notes** (Lint: Existing, MD028 in part): Several notes in the same place SHOULD be grouped in one blockquote as a bullet list.

Example (Markdown, illustrative):

```md
> **Note:** This is a single-item note.

> **Notes:**
>
> * This is the first note.
> * This is the second note, which provides additional information.
```

#### Status Notes

* **ED-CAL-21 Informative Status Note** (Lint: Custom): Each of the following files MUST have an informative, non-normative status note directly below its first heading. The note uses the `**Note:**` label (ED-CAL-03).
  * `specification/overview.md`
  * `specification/supported_features/supported_features_overview.md`
  * `specification/appendix/appendix_overview.md`
* **ED-CAL-22 Status Note Scope** (Lint: Review): The scope of each status note is set as follows:
  * Each note MUST refer only to the section identified by its heading (for example, "The Appendix").
  * A note MUST NOT be placed under the subheadings of that heading, including a heading that comes from a nested file.
  * The Conventions section in `specification/overview.md` MUST identify the same headings and exceptions as the corresponding notes, and SHOULD link to each of those headings.

Example (Markdown, illustrative):

```md
> **Note:** The Appendix, except the Rounding Variance Tolerance appendix entry, is informative and non-normative. It does not define requirements.
```

#### Exceptions

* **ED-CAL-09 Where Exceptions Appear** (Lint: Custom): Exception callouts MAY be used only in guideline documents and in non-normative explanation. For conditions in requirements, see [Explicit Conditions in Normative Requirements](normative-requirements-guidelines.md#explicit-conditions-in-normative-requirements).
* **ED-CAL-10 Exception Format** (Lint: Custom): Exceptions MUST NOT use blockquote syntax or headings.
* **ED-CAL-11 Exception Label** (Lint: Custom): An exception MUST begin with `**Exception:**` for one item or `**Exceptions:**` for a bullet list. No other term (for example, "Special Case" or "Caveat") is allowed. The label MAY add a qualifier `for <Topic>` before the colon (for example, `**Exception for Nullability:**`), with `<Topic>` in title case:
  * The Normative Requirements Guidelines SHOULD use a qualifier, to support cross-referencing and automated processing.
  * Other guideline documents MAY use a qualifier.
  * When qualifiers are used, they SHOULD be used consistently throughout the document.
* **ED-CAL-13 Exception Placement** (Lint: Review): An exception MUST be clearly associated with the content it modifies and SHOULD be placed immediately after it. When other content comes between them, the content SHOULD point to the exception.
* **ED-CAL-14 Exception Layout** (Lint: Custom): A single exception MUST be plain text on the same line as the label. Several exceptions MUST be a bullet list, separated from the label by a blank line.

Example (Markdown, illustrative):

```md
**Exception:** This rule does not apply to the glossary file.

**Exceptions:**

* This rule does not apply when ChargeCategory is "Adjustment".
* This rule does not apply when ChargeCategory is "Tax".
```

### Example Conventions

* **ED-CAL-15 Valid Values in Examples** (Lint: Review): Examples MUST use valid combinations of values defined in the specification.
* **ED-CAL-16 No New Terminology** (Lint: Heuristic): Examples MUST NOT introduce terminology that the specification does not define.
* **ED-CAL-20 Brand-Free Identifiers** (Lint: Heuristic): Resource, host and pod-level identifiers in examples in `specification/appendix/` MUST use neutral, brand-free labels (for example, `host-prod-07` or `pod-orders-01`) rather than labels derived from fictitious customer or data generator names, so that an identifier does not read as an extra, unintended entity in the example.

Example (identifiers, illustrative):

```text
Correct: host-prod-07, pod-orders-01
Incorrect: examplecorp-host-07, datagen-pod-01
```

### Code and JSON

* **ED-COD-01 Fenced Code Blocks** (Lint: Existing, MD040, MD046 and MD048): Code and JSON MUST be in fenced code blocks with a language tag (for example, `json` or `sql`).
* **ED-COD-02 Valid JSON** (Lint: Existing (partial), `test_json_blocks.py`): Every block fenced as `json` MUST parse as JSON. The test parses `json` blocks whose fence starts at column 0 in `appendix/`, `datasets/`, `operating_model_conditions/` and `supported_features/`; it does not check indented fences or other folders.
* **ED-COD-04 JSON Indentation** (Lint: Custom): JSON MUST be indented with two spaces per level. A block MUST NOT start with a leading offset: the opening `{` or `[` is at the start of the line.
* **ED-COD-05 Valid SQL** (Lint: Existing, `test_sql_blocks.py`): Every block fenced as `sql` in `datasets/` and `supported_features/` MUST be valid SQL, and its column references MUST be FOCUS Column IDs, custom columns (`x_` prefix) or names defined in the query (for example, column aliases, CTE names or table aliases).

Example (Markdown, illustrative):

```json
{
  "key1": "value1",
  "key2": true,
  "key3": 123
}
```

### Tables

* **ED-TBL-01 Markdown or HTML** (Lint: Heuristic): Tables MUST be written in Markdown. An HTML table MAY be used only when the table needs merged rows or columns, embedded images or multi-line cell content, or another layout that reviewers agree Markdown cannot express reliably.
* **ED-TBL-02 Markdown Table Padding** (Lint: Custom): For this rule, a table's width is measured in the Markdown source as if padded, with every column as wide as its longest cell or three characters, whichever is greater, and exactly one space between each pipe and the cell content.
  * When the width is less than 120 characters, the table SHOULD be padded so that the pipes align vertically in all rows.
  * When the width is 120 characters or more, the table SHOULD use exactly one space between each pipe and the cell content, without additional padding.

Example (HTML, illustrative):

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

## Column Editorial Rules

This section holds only what is specific to columns. It does not repeat or override a core rule.

### Column Examples

#### Pricing Quantity

For a complete column definition, see [Pricing Quantity](../../specification/datasets/cost_and_usage/columns/pricingquantity.md).

## Retired Rule IDs

These IDs were merged, moved or removed. They are not reused.

| Retired ID | Now covered by                                                                |
| ---------- | ----------------------------------------------------------------------------- |
| ED-SCP-04  | Removed (the reference example now links to the spec)                         |
| ED-STR-04  | ED-STR-03                                                                     |
| ED-REF-01  | ED-REF-03                                                                     |
| ED-REF-02  | ED-REF-03                                                                     |
| ED-REF-05  | ED-SCP-01                                                                     |
| ED-REF-07  | ED-REF-06                                                                     |
| ED-REF-10  | ED-REF-09                                                                     |
| ED-REF-12  | Normative Requirements Guidelines                                             |
| ED-LST-04  | ED-LST-02                                                                     |
| ED-LST-05  | ED-LST-02                                                                     |
| ED-LST-06  | Normative Requirements Guidelines                                             |
| ED-LST-07  | Normative Requirements Guidelines                                             |
| ED-CAL-04  | ED-CAL-03                                                                     |
| ED-CAL-12  | ED-CAL-11                                                                     |
| ED-CAL-17  | ED-STR-03                                                                     |
| ED-CAL-18  | Removed (the Example-section note was dropped; ED-CAL-21 covers status notes) |
| ED-CAL-19  | Removed (ED-CAL-05 and ED-WRD-07 cover its rules)                             |
| ED-COD-03  | ED-COD-02                                                                     |
