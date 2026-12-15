# Semantic Tag Conversion Rules

This document states every rule `tag_sources.py` uses to convert references written in today's conventions into semantic tags (FR #2779), and the [Conversion Process](#conversion-process) that applies them. For each rule, it names the step that applies it, the Editorial Guidelines sections the rule is based on, and the cases it must handle.

It serves three purposes:

* **Review.** A conversion PR is reviewed by checking that it applies only the rules of its step, using the converter's report and the rendered comparison as evidence.
* **Tests.** Every case below is a test. `tests/test_conversion_rules.py` runs each case through the converter and fails when the result differs from the case.
* **Change tracking.** The [Guideline Sections](#guideline-sections) table records a fingerprint of each cited guideline section. When a section changes, a test fails until someone checks the rules that cite it and updates the fingerprint.

The rules here decide which text becomes which tag. How a tag is published (which mention links, which renders in italics) is decided by the resolver, following [Linking](../../../guidelines/contributors/editorial-guidelines.md#linking) and [Semantic Tags](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags) in the Editorial Guidelines. Which rules are approved for the conversion PRs is decided in AI #2861.

## Conversion Process

A file is converted in two steps, each in its own PR. The file's `semantic:` front matter records the step each tag kind has reached ([Semantic Tags > Conversion Status](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags)).

| Step | What runs | Who decides | Status afterwards |
| :--- | :--- | :--- | :--- |
| 1. Certain conversion | `convert_all.sh` (or `tag_sources.py`) with the [Certain Rules](#certain-rules) | Reviewers spot-check the PR, since these rules match only entity references | `mechanical`, written by the converter |
| 2. Review | `convert_all.sh --heuristic` with the [Heuristic Rules](#heuristic-rules), then the [Semantic Review](semantic-review.md) of each file | A person decides every heuristic proposal and every semantic review finding | `reviewed`, written by that person |

* **Step 1** changes no visible word. Hand-written links render as before (`{.link}` keeps those that are not the first occurrence), with two exceptions the guidelines require: a first occurrence that had no link gains one ([Linking](../../../guidelines/contributors/editorial-guidelines.md#linking)), and a link to a glossary term written without italics gains them ([Entity and Glossary References > Glossary Links](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references)). The rendered comparison shows each added link. The known failure modes of these rules keep today's output (e.g., a link to the wrong entity stays a link to the same entity), so a step 1 PR can cover many files at once.
* **Step 2** is when people read the files. The heuristic rules propose tags that may be wrong (see each rule's known failure modes), so each proposal in the PR diff is accepted or reverted. The [Semantic Review](semantic-review.md) then reads each file for meaning, to find tags that are wrong in context and references no rule can find, and a person decides each finding. A step 2 PR covers an area a reviewer can read in full. Its description states that the semantic review was done and lists the findings that were rejected, with the reason. The person who decides the last of them sets each kind to `reviewed`. The converter never writes `reviewed`.
* **After step 2,** `tag_sources.py --check` (FOCUS021) still reruns the certain rules for every kind a file lists, so a reference added later in today's conventions is caught. It does not rerun the heuristic rules, so a proposal a person reverted stays reverted.

Which rules are approved for each step is decided in AI #2861.

## How to Read the Cases

Each rule has a **Basis** (the guideline sections it rests on, or "None" with the reason), a **Step** (Certain, Heuristic, or Both), a description, and cases. A case is a block like this:

```text
File: datasets/cost_and_usage/columns/billedcost.md
Kinds: col
Before: ChargeCategory MUST be null for a *charge*.
After: [ChargeCategory](#col) MUST be null for a *charge*.
```

* **File** is the path of the source file, relative to `specification/`. The path decides the file's dataset and which entity it defines.
* **Step** runs the case in that step, when it differs from the rule's. A case of a Certain rule runs the certain conversion. A case of a Heuristic rule, or of a rule for Both, runs the review step, which applies the certain rules too.
* **Kinds** limits the conversion to those tag kinds, as `--kinds` does. Without it, every kind is converted.
* **Before** and **After** are the file's text before and after conversion. Each is either the rest of the line, or the lines that follow it up to the next field. `After: unchanged` means the converter leaves the text as written.
* **After** leaves out the `semantic:` front matter every conversion adds, unless the case shows it (see [Conversion Status](#conversion-status)).
* **Review** is text the converter's report must include for that file, as a NEEDS-REVIEW item left for a person.

The cases run against a small test registry in `tests/conversion_fixture.py`, not the specification's own, so a change to the specification does not change them. Its entities are named after real ones:

* Datasets CostAndUsage, InvoiceDetail, and BillingPeriod.
* Columns BilledCost (in CostAndUsage and InvoiceDetail), ChargeCategory ("Usage", "Tax"), ChargeClass ("Correction"), ContractApplied, and Tags, all in CostAndUsage, and BillingPeriodStatus ("Open") in BillingPeriod.
* Attribute DateTimeFormat ("Date/Time Format"), operating model condition IncludesRegions, JSON object ContractAppliedObject and schema ContractAppliedObjectSchema, and metadata DataGenerator and Schema.
* Glossary terms charge, billing period, and commitment discount.

Each rule has at least one case that converts and at least one that leaves text as written or reports it for review.

## Order

The converter reads a file once, line by line. The certain conversion applies only the Certain rules below; the review step applies all of them:

1. When the file has no dataset of its own, it first decides whether the [File Dataset](#file-dataset) rule applies.
2. It skips the lines the [Exclusions](#exclusions) cover.
3. On each other line, it sets code spans aside, then converts hand-written links ([Entity Links](#entity-links)), then italic phrases ([Italic Glossary Terms](#italic-glossary-terms)), then Display Names ([Plain Display Names](#plain-display-names)), then IDs and the file's own values ([Plain Entity IDs](#plain-entity-ids), [Values of the File's Own Column](#values-of-the-files-own-column)), and last, values after a column reference ([Values After a Column Reference](#values-after-a-column-reference)). Each step only touches text that is still outside a link.
4. It records each converted kind in the file's front matter ([Conversion Status](#conversion-status)).

Running the converter again on its own output changes nothing. `tag_sources.py --check` relies on this for the certain rules.

## Certain Rules

These rules carry over what today's markup already says, or match text that can only be an entity reference (an ID of more than one word, or an allowed value right after its column). A reference converts to the entity its current markup names, even when the markup looks wrong. The checks report those cases, and they are corrected separately. The certain conversion (step 1 of the [Conversion Process](#conversion-process)) applies only these rules, and `tag_sources.py --check` reruns them.

### Entity Links

**Basis:** [Linking > Linking on First Occurrence](../../../guidelines/contributors/editorial-guidelines.md#linking), [Entity and Glossary References > Display Names Formatting](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Entity and Glossary References > Glossary Links](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Semantic Tags > Link Attribute](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags)

**Step:** Certain

A hand-written link to an entity's anchor becomes the shortest tag that resolves to the same entity. Emphasis that wraps the whole link text is dropped, since the build sets the style. When the link text does not name the entity, the tag carries an explicit ID. In a file with no dataset, a column tag names the column's dataset (a Qualifier), as the Editorial Guidelines recommend. A column tag with a dataset qualifier the file's dataset makes unnecessary loses the qualifier, unless the link text is qualified too.

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: See [Charge Category](#datamodel.costandusage.chargecategory) and [*charge*](#glossary:charge).
After: See [Charge Category](#col) and [charge](#term).
```

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: The [category](#datamodel.costandusage.chargecategory) of the charge.
After: The [category](#col:ChargeCategory) of the charge.
```

```text
File: supported_features/sample.md
Before: See the [category definition](#datamodel.costandusage.chargecategory).
After: See the [category definition](#col:CostAndUsage.ChargeCategory).
```

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: [BilledCost](#col:CostAndUsage.BilledCost) MUST be a number.
After: [BilledCost](#col) MUST be a number.
```

```text
File: supported_features/sample.md
Before: [Billed Cost](#datamodel.invoicedetail.billedcost) and ChargeCategory.
After: [Billed Cost](#col:InvoiceDetail.BilledCost) and [ChargeCategory](#col:CostAndUsage.ChargeCategory).
```

```text
File: supported_features/sample.md
Before: [CostAndUsage.BilledCost](#datamodel.costandusage.billedcost) and [InvoiceDetail.BilledCost](#datamodel.invoicedetail.billedcost) match.
After: [CostAndUsage.BilledCost](#col:CostAndUsage.BilledCost) and [InvoiceDetail.BilledCost](#col:InvoiceDetail.BilledCost) match.
```

A link whose text names a different entity than its target is converted to its target, as written, and reported. The resolver reports it as well (FOCUS011).

```text
File: supported_features/sample.md
Before: A [Charge Class](#datamodel.costandusage.chargecategory) link.
After: A [Charge Class](#col:CostAndUsage.ChargeCategory) link.
Review: link text "Charge Class" names ChargeClass, but the link points to ChargeCategory
```

Links to anchors that are not entities (e.g., a subsection) and links outside the specification are left as written.

```text
File: supported_features/sample.md
Before: See [the overview](#datamodel.costandusage.overview) and [FinOps](https://finops.org).
After: unchanged
```

An italic link to an entity that is not a glossary term is used like a glossary term. A tag for the entity would drop the italics, so the link is left as written and reported.

```text
File: supported_features/sample.md
Before: The [*data generator*](#metadata.datagenerator) sets it.
After: unchanged
Review: italic link "data generator" points to meta DataGenerator, not a glossary term
```

```text
File: supported_features/sample.md
Before: It uses [*Date/Time Format*](#attributes.date/timeformat).
After: unchanged
Review: italic link "Date/Time Format" points to attr DateTimeFormat, not a glossary term
```

A hand-written link the build would not link where it is, because it is not the first occurrence of its entity in the file (or in its glossary entry) or it links to the entity the file defines, becomes a tag followed by `{.link}` and is reported. The built specification keeps the link, and a person decides whether it stays. A first occurrence that was not linked becomes a tag like any other, so the build links it.

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: See [Charge Category](#datamodel.costandusage.chargecategory), then [ChargeCategory](#datamodel.costandusage.chargecategory) again.
After: See [Charge Category](#col), then [ChargeCategory](#col){.link} again.
Review: hand-written link "ChargeCategory" kept as [ChargeCategory](#col){.link}: not its first occurrence in the file
```

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: ChargeCategory is set. See [ChargeCategory](#datamodel.costandusage.chargecategory).
After: [ChargeCategory](#col) is set. See [ChargeCategory](#col){.link}.
Review: kept as [ChargeCategory](#col){.link}: not its first occurrence in the file
```

```text
File: supported_features/sample.md
Before: A [*charge*](#glossary:charge) is billed. Each [*charge*](#glossary:charge) has a cost.
After: A [charge](#term) is billed. Each [charge](#term){.link} has a cost.
Review: kept as [charge](#term){.link}: not its first occurrence in the file
```

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: [Billed Cost](#datamodel.costandusage.billedcost) is a cost.
After: [Billed Cost](#col){.link} is a cost.
Review: kept as [Billed Cost](#col){.link}: the entity this file defines
```

**Known failure modes:**

* A link to the wrong entity becomes a tag for the same wrong entity.
* A repeated link that was a mistake is kept, with `{.link}`, until a person removes it.

### Plain Entity IDs

**Basis:** [Entity and Glossary References > Entity ID Formatting](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Entity and Glossary References > Entity ID Case](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references)

**Step:** Certain

A ColumnId, dataset ID, attribute ID, operating model condition ID, JSON object or schema ID, or metadata ID of more than one word (e.g., BilledCost, not Tags), written as plain text, becomes a tag. An ID of one word is left to [One-Word Entity IDs](#one-word-entity-ids), since it may be an ordinary word. This includes the file's own entity. A column resolves in the file's dataset. When it is not in the file's dataset but only one other dataset defines it, the tag names that dataset. In a file with no dataset, every column tag names its dataset.

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: ChargeClass MUST be null when ChargeCategory is "Tax".
After: [ChargeClass](#col) MUST be null when [ChargeCategory](#col) is ["Tax"](#val:CostAndUsage.ChargeCategory).
```

```text
File: supported_features/sample.md
Before: CostAndUsage, DateTimeFormat, IncludesRegions, ContractAppliedObjectSchema, DataGenerator and Schema.
After: [CostAndUsage](#ds), [DateTimeFormat](#attr), [IncludesRegions](#omc), [ContractAppliedObjectSchema](#schema), [DataGenerator](#meta) and Schema.
```

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: BillingPeriodStatus MUST be "Open".
After: [BillingPeriodStatus](#col:BillingPeriod.BillingPeriodStatus) MUST be ["Open"](#val:BillingPeriod.BillingPeriodStatus).
```

A dataset qualifier written in the text is kept. The head of a property path is left as written.

```text
File: supported_features/sample.md
Before: CostAndUsage.BilledCost MUST be a number.
After: [CostAndUsage.BilledCost](#col:CostAndUsage.BilledCost) MUST be a number.
```

```text
File: supported_features/sample.md
Before: ContractAppliedObject.Elements MUST be an array.
After: unchanged
```

A ColumnId that several datasets define, in a file with no dataset, is left as written and reported.

```text
File: supported_features/sample.md
Before: BilledCost MUST be a number.
After: unchanged
Review: col "BilledCost" exists in several datasets (CostAndUsage, InvoiceDetail)
```

### Values After a Column Reference

**Basis:** [Entity and Glossary References > Column Values](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Wording > State and Conditions](../../../guidelines/contributors/editorial-guidelines.md#wording)

**Step:** Certain

A quoted value right after a column reference and `is`, `is not`, `MUST be`, `MUST NOT be`, `equals`, `=`, or `!=` becomes a value tag when it is one of that column's allowed values. The tag names the column's dataset.

```text
File: supported_features/sample.md
Before: [ChargeCategory](#col) is "Usage".
After: [ChargeCategory](#col) is ["Usage"](#val:CostAndUsage.ChargeCategory).
```

The column reference can be a hand-written link that becomes a tag in the same run, or a tag with `{.link}`.

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: See [Charge Category](#datamodel.costandusage.chargecategory). Then [Charge Category](#datamodel.costandusage.chargecategory) is "Tax".
After: See [Charge Category](#col). Then [Charge Category](#col){.link} is ["Tax"](#val:CostAndUsage.ChargeCategory).
```

A quoted string that is not one of the column's allowed values is left as written. The resolver would report it (FOCUS008) if it were tagged.

```text
File: supported_features/sample.md
Before: [ChargeCategory](#col) is "Credit".
After: unchanged
```

```text
File: supported_features/sample.md
Before: When ChargeCategory is "Tax", ChargeClass MUST be "Correction".
After: When [ChargeCategory](#col:CostAndUsage.ChargeCategory) is ["Tax"](#val:CostAndUsage.ChargeCategory), [ChargeClass](#col:CostAndUsage.ChargeClass) MUST be ["Correction"](#val:CostAndUsage.ChargeClass).
```

## Heuristic Rules

These rules match text that may or may not be an entity reference: italics that may be emphasis, a one-word ID that may be an ordinary word, a Display Name that may mean the concept, a quoted string that may be another column's value, or a dataset decided from context. A wrong result looks like a deliberate choice. They run only in the review step (step 2 of the [Conversion Process](#conversion-process)), with `tag_sources.py --heuristic`, and each change they make is a proposal a person accepts or reverts. `--check` does not rerun them, so a reverted proposal stays reverted.

### Italic Glossary Terms

**Basis:** [Entity and Glossary References > Glossary Links](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Entity and Glossary References > Unlinked Glossary Mentions](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references)

**Step:** Heuristic

An italic phrase outside a link becomes a term tag when it is a glossary term or its plural. Other italics and bold text are left as written.

```text
File: supported_features/sample.md
Before: Each *charges* and *commitment discounts* has *emphasis*.
After: Each [charges](#term) and [commitment discounts](#term) has *emphasis*.
```

```text
File: supported_features/sample.md
Before: Each **charge** is bold.
After: unchanged
```

**Known failure modes:** Italics used for emphasis on a phrase that is also a glossary term become a term tag.

### One-Word Entity IDs

**Basis:** [Entity and Glossary References > Entity ID Formatting](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Entity and Glossary References > Entity ID Case](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references)

**Step:** Heuristic

A ColumnId of one word (e.g., Tags), or another entity ID of one word, written as plain text, becomes a tag in the same way as [Plain Entity IDs](#plain-entity-ids). One-word metadata IDs (e.g., Schema) are not converted, because they are also ordinary words.

```text
File: supported_features/sample.md
Before: Tags MUST be a JSON object, and Schema is a word.
After: [Tags](#col:CostAndUsage.Tags) MUST be a JSON object, and Schema is a word.
```

The certain conversion leaves one-word IDs as written.

```text
File: supported_features/sample.md
Step: Certain
Before: Tags MUST be a JSON object.
After: unchanged
```

**Known failure modes:** A one-word ID that is also an ordinary word becomes a tag wherever it appears with its capitalization, including at the start of a sentence:

```text
File: supported_features/sample.md
Before: Tags are key-value pairs.
After: [Tags](#col:CostAndUsage.Tags) are key-value pairs.
```

### Plain Display Names

**Basis:** [Entity and Glossary References > Entity Display Name References](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Entity and Glossary References > Display Names Formatting](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references)

**Step:** Heuristic

A Display Name in plain text becomes a tag when it is written exactly as defined, names one entity, and is not also a glossary term. It must have at least two words, unless it names the file's own entity. It must sit outside quotes, headings, and code. Metadata names count only in files under `metadata/`.

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: Billed Cost represents the cost. Charge Category is set.
After: [Billed Cost](#col) represents the cost. [Charge Category](#col) is set.
```

```text
File: metadata/sample.md
Before: Data Generator sets it.
After: [Data Generator](#meta) sets it.
```

```text
File: supported_features/sample.md
Before: Charge Category and Billing Period and Date/Time Format.
After: [Charge Category](#col:CostAndUsage.ChargeCategory) and Billing Period and [Date/Time Format](#attr).
Review: plain display name "Billing Period"; also a glossary term
```

```text
File: supported_features/sample.md
Before: Billed Cost represents the cost.
After: unchanged
Review: plain display name "Billed Cost"; col "BilledCost" exists in several datasets
```

```text
File: supported_features/sample.md
Before: Data Generator sets it.
After: unchanged
Review: plain display name "Data Generator"; metadata name outside the metadata section
```

```text
File: supported_features/sample.md
Before: The "Charge Category" label and the charge category.
After: unchanged
```

A plural of a Display Name of more than one word is not the entity's name, so a tag for it needs an Explicit ID. The converter leaves the plural as written and reports it, with the tag that would name the entity. A plural that is itself a name or a glossary term is left to the rules above.

```text
File: datasets/cost_and_usage/columns/billedcost.md
Before: Multiple Billed Costs are summed, and Charge Categories differ.
After: unchanged
Review: plural display name "Billed Costs" of col BilledCost; a tag for it needs an Explicit ID, e.g., [Billed Costs](#col:BilledCost)
Review: plural display name "Charge Categories" of col ChargeCategory
```

```text
File: supported_features/sample.md
Before: Charge Classes and Billed Costs.
After: unchanged
Review: plural display name "Charge Classes" of col ChargeClass; a tag for it needs an Explicit ID, e.g., [Charge Classes](#col:CostAndUsage.ChargeClass)
Review: plural display name "Billed Costs"; col "BilledCost" exists in several datasets
```

Glossary terms are different: a plural of a glossary term resolves to the term, so `*charges*` becomes `[charges](#term)` (see [Italic Glossary Terms](#italic-glossary-terms)).

**Known failure modes:** Title Case words that mean the concept rather than the entity become a tag. A plural is formed by the regular English rules on the last word, so an irregular plural is not found.

### Values of the File's Own Column

**Basis:** [Entity and Glossary References > Column Values](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references)

**Step:** Heuristic

In a column file, a quoted string that is one of that column's allowed values becomes a value tag. A quoted value of another column is left to the rule above.

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Before: The value "Correction" and the word "Tax".
After: The value ["Correction"](#val:ChargeClass) and the word "Tax".
```

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Before: The word "Tax" and the phrase "not a value".
After: unchanged
```

**Known failure modes:** A quoted value of another column that has the same string becomes a tag for the file's own column.

### File Dataset

**Basis:** [Semantic Tags > Datasets](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags)

**Step:** Heuristic

A file outside `datasets/` with no `dataset:` front matter gets one when every column it references that only one dataset defines is in the same dataset, and it uses a column that several datasets define. That column then resolves in the inferred dataset, and the file's column tags need no Qualifier. When no dataset is added, every column tag names its dataset instead. Evidence is every such column, in any form: a hand-written link, a tag, a plain ColumnId, or a plain Display Name.

```text
File: appendix/example.md
Before: ChargeCategory is "Usage" and [Billed Cost](#datamodel.costandusage.billedcost) and BilledCost.
After:
---
dataset: CostAndUsage
---

[ChargeCategory](#col) is ["Usage"](#val:CostAndUsage.ChargeCategory) and [Billed Cost](#col) and [BilledCost](#col).
```

```text
File: supported_features/sample.md
Before: [Billed Cost](#datamodel.invoicedetail.billedcost) in invoices.
After:
---
dataset: InvoiceDetail
---

[Billed Cost](#col) in invoices.
```

When the evidence points to more than one dataset, or there is none, no dataset is added. See the fifth case under [Entity Links](#entity-links) and this one:

```text
File: appendix/example.md
Before: BilledCost MUST be a number.
After: unchanged
Review: col "BilledCost" exists in several datasets
```

**Known failure modes:** A shared ColumnId meant for another dataset resolves to the inferred one. The rendered comparison cannot show this, because the text was plain before.

## Exclusions

### Headings, Code, and Raw HTML

**Basis:** [Semantic Tags > Formatting](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags) and [Header Syntax](../../../guidelines/contributors/markdownpp-guidelines.md#header-syntax) for headings. None in the Editorial Guidelines for code and raw HTML: code is shown as written, and the resolver does not read HTML.

**Step:** Both
Headings, code spans, code blocks, and lines that start with an HTML tag are left as written. The second case shows the same references converted in prose.

````text
File: datasets/cost_and_usage/columns/chargeclass.md
Before:
## Charge Category and ChargeCategory

Use `ChargeCategory` here.

```sql
SELECT ChargeCategory
```

<td>ChargeCategory and *charge*</td>
After: unchanged
````

````text
File: datasets/cost_and_usage/columns/chargeclass.md
Before:
## Charge Category and ChargeCategory

Use `ChargeCategory` here, unlike ChargeCategory.

```sql
SELECT ChargeCategory
```

<td>ChargeCategory and *charge*</td>
After:
## Charge Category and ChargeCategory

Use `ChargeCategory` here, unlike [ChargeCategory](#col).

```sql
SELECT ChargeCategory
```

<td>ChargeCategory and *charge*</td>
````

### Definition Sections

**Basis:** None in the Editorial Guidelines. These sections define the entity's ID and name, which the registry reads from them as written.

**Step:** Both
The Column ID, Display Name, Attribute ID, Attribute Name, Operating Model Condition ID, Dataset ID, Metadata ID, Metadata Name, Object ID, Object Display Name, Value ID, and Value Display Name sections are left as written. The second case shows the same name converted in the Description.

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Before:
## Column ID

ChargeClass

## Display Name

Charge Class
After: unchanged
```

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Before:
## Column ID

ChargeClass

## Display Name

Charge Class

## Description

Charge Class is set.
After:
## Column ID

ChargeClass

## Display Name

Charge Class

## Description

[Charge Class](#col) is set.
```

### Tables Outside Content Constraints

**Basis:** [Linking](../../../guidelines/contributors/editorial-guidelines.md#linking), whose exceptions link every reference in Content Constraints

**Step:** Both
Tables in Content Constraints sections are converted cell by cell, and each cell keeps its width so the columns stay aligned. Other tables (example data, catalogs of entities) are left as written, and the report counts their rows that hold references.

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Before:
## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |
After:
## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#ds)                     |
```

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Before:
## Example

| Column         | Value |
| :------------- | :---- |
| ChargeCategory | "Tax" |
After: unchanged
```

### Front Matter

**Basis:** [Semantic Tags > Front Matter](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags)

**Step:** Both
Front matter is not converted, and keys other than `dataset:` and `semantic:` are kept as written.

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Before:
---
aliases: [ChargeCategory class]
---

No references here.
After: unchanged
```

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Before:
---
aliases: [class]
---

ChargeCategory is set.
After:
---
aliases: [class]
---

[ChargeCategory](#col) is set.
```

## Conversion Status

### Kinds and Status

**Basis:** [Semantic Tags > Conversion Status](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags)

**Step:** Both
Each converted kind is recorded as `mechanical` in the file's `semantic:` front matter, in the order of the tag kinds, in either step. A kind already listed as `reviewed` keeps that status, and only a person sets it (see [Conversion Process](#conversion-process)). A kind the run does not convert is left as written. Because every converted file gets `semantic:` front matter, a converted file meets the requirement that a file with a semantic tag has it.

Kinds the file already lists as `mechanical` are converted again with the kinds asked for, because one kind's rule can depend on another's tags: a value after a column reference becomes a tag only once the column reference is one.

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Kinds: col
Before:
---
semantic:
  val: mechanical
---

ChargeCategory is "Tax".
After:
---
semantic:
  col: mechanical
  val: mechanical
---

[ChargeCategory](#col) is ["Tax"](#val:CostAndUsage.ChargeCategory).
```

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Kinds: col
Before: ChargeCategory MUST be null for a *charge*.
After:
---
semantic:
  col: mechanical
---

[ChargeCategory](#col) MUST be null for a *charge*.
```

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Kinds: col,term
Before:
---
semantic:
  col: reviewed
---

ChargeCategory MUST be null for a *charge*.
After:
---
semantic:
  col: reviewed
  term: mechanical
---

[ChargeCategory](#col) MUST be null for a [charge](#term).
```

```text
File: datasets/cost_and_usage/columns/chargeclass.md
Kinds: term
Before: The ChargeCategory of a **charge**.
After: unchanged
```

## Guideline Sections

Each guideline section a rule cites, the rules that cite it (separated by semicolons), and a fingerprint of its text. A section is a heading, or an item under it: a bold label in a list or paragraph. When a test reports that a fingerprint changed, read the section, check the rules that cite it, update them and their cases where the section now says something different, and then update the fingerprint. `python3 tests/test_conversion_rules.py` prints the current table.

| Guideline | Section | Cited by | Fingerprint |
| :--- | :--- | :--- | :--- |
| `editorial-guidelines.md` | Entity and Glossary References > Column Values | Values After a Column Reference; Values of the File's Own Column | `f88ebc8be801` |
| `editorial-guidelines.md` | Entity and Glossary References > Display Names Formatting | Entity Links; Plain Display Names | `c2cc16ddc187` |
| `editorial-guidelines.md` | Entity and Glossary References > Entity Display Name References | Plain Display Names | `680a51076100` |
| `editorial-guidelines.md` | Entity and Glossary References > Entity ID Case | Plain Entity IDs; One-Word Entity IDs | `00e0d0053f48` |
| `editorial-guidelines.md` | Entity and Glossary References > Entity ID Formatting | Plain Entity IDs; One-Word Entity IDs | `06337462c8ed` |
| `editorial-guidelines.md` | Entity and Glossary References > Glossary Links | Entity Links; Italic Glossary Terms | `c98fe83fa2ac` |
| `editorial-guidelines.md` | Entity and Glossary References > Unlinked Glossary Mentions | Italic Glossary Terms | `3eae17d7f6c3` |
| `editorial-guidelines.md` | Linking | Tables Outside Content Constraints | `b6e1bdba86e9` |
| `editorial-guidelines.md` | Linking > Linking on First Occurrence | Entity Links | `eff78a9d8dad` |
| `editorial-guidelines.md` | Semantic Tags > Conversion Status | Kinds and Status | `efd69724e9a7` |
| `editorial-guidelines.md` | Semantic Tags > Datasets | File Dataset | `eb6aba9247a4` |
| `editorial-guidelines.md` | Semantic Tags > Formatting | Headings, Code, and Raw HTML | `d752607bcc0c` |
| `editorial-guidelines.md` | Semantic Tags > Front Matter | Front Matter | `137049e83ecd` |
| `editorial-guidelines.md` | Semantic Tags > Link Attribute | Entity Links | `a39025ed3b1b` |
| `editorial-guidelines.md` | Wording > State and Conditions | Values After a Column Reference | `83a7f50de452` |
| `markdownpp-guidelines.md` | Header Syntax | Headings, Code, and Raw HTML | `4a7e36b8f42c` |

## Where the Rules and the Guidelines Differ

These are inconsistencies to resolve, either in the rules or in the guidelines:

* Entity and Glossary References > Column Values requires values in double quotes and not in backticks (e.g., "Tax"). The examples in Wording > State and Conditions write them in backticks (e.g., `Purchase`). The value rules convert only values in double quotes.
* Linking does not state when a reference that is not the first occurrence is linked. AGENTS.md exempts functional links using different anchor text, and the Editorial Guidelines do not. [Entity Links](#entity-links) keeps every such hand-written link, with `{.link}`, for a person to decide.
* Linking makes no exception for tables other than Content Constraints, but [Tables Outside Content Constraints](#tables-outside-content-constraints) leaves them as written. AI #2861 decides this.
