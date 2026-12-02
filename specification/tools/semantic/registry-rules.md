# Entity Registry Rules

This document states how `build_registry.py` finds each kind of FOCUS entity in the specification source, what it records for each, and which checks it runs (FR #2779). For each kind, it names the guideline sections that justify reading the entity that way. The registry is what semantic tags resolve against: a tag can only name an entity the registry holds.

It serves three purposes:

* **Review.** The registry is derived from the structure of the source files, so a reviewer can see here which structure it depends on and why.
* **Tests.** Every case below is a test. `tests/test_registry_rules.py` builds a small specification from each case's files and fails when the registry entries or findings differ from the case.
* **Change tracking.** The [Guideline Sections](#guideline-sections) table records a fingerprint of each cited guideline section. When a section changes, a test fails until someone checks the rules that cite it and updates the fingerprint.

Much of the structure the registry reads is existing practice that no guideline states. Each rule says so in its **Basis**, and [What the Guidelines Do Not State](#what-the-guidelines-do-not-state) lists it in one place. A finding means two places that should agree do not. It does not say which one is wrong.

How references are converted to tags is in [Conversion Rules](conversion-rules.md). The check codes are summarized in the [README](README.md#check-codes).

## How to Read the Cases

Each rule has a **Basis**, a table of what it records, its checks, and cases. A case is a block like this:

```text
File: attributes/numericformat.md
# Numeric Format

## Attribute ID

NumericFormat

## Attribute Name

Numeric Format
Entries:
{"type": "attr", "id": "NumericFormat", "display": "Numeric Format", "anchor": "attributes.numericformat", "source": "attributes/numericformat.md", "aliases": []}
Findings: none
```

* **File** gives a path relative to `specification/`, followed by the file's content. A case may list several files.
* **Entries** lists every registry entry read from the case's files, one JSON object per line, exactly as the registry writes it.
* **Findings** lists every finding, as the level, the code, and the start of the message (or a part of it). `none` means the case reports nothing.

Every case starts from a base tree that reports nothing: `datasets/data_model.md` ("# Data Model"), the Cost and Usage dataset in `datasets/costandusage/dataset.md` (Dataset ID CostAndUsage), and empty overviews for attributes, operating model conditions, schemas, metadata, and the glossary. A case's files are added to it, or replace a base file at the same path.

## What an Entry Records

| Field | What it is | Kinds |
| :--- | :--- | :--- |
| `type` | The tag kind: `col`, `val`, `ds`, `attr`, `omc`, `obj`, `schema`, `meta`, or `term` | All |
| `id` | The entity's ID, from its ID section (or the glossary key) | All |
| `display` | The entity's name, from its name section (or the glossary term) | All |
| `anchor` | The anchor the assembled specification gives the entity's heading | All |
| `source` | The defining file, relative to `specification/` | All |
| `aliases` | Other names from front matter | All |
| `dataset` | The Dataset ID of the folder the file is in | `col`, `val`, `obj` |
| `column` | The Column ID of the column that defines it | `val`, `obj` |
| `value` | The value as written in the Allowed Values table | `val` |
| `collection` | The Metadata ID of the collection that contains it, absent at the top level | `meta` |

Anchors follow the markdown-pp anchor rules: each heading is lowercased, whitespace, commas, and parentheses are removed, and the headings above it are joined with dots (e.g., "Data Model" > "Cost and Usage" > "Billed Cost" gives `datamodel.costandusage.billedcost`).

## Entity Kinds

### Datasets

**Basis:** [Overview and Purpose > FOCUS datasets](../../../guidelines/contributors/normative-requirements-guidelines.md#overview-and-purpose), [Dataset Entities](../../../guidelines/contributors/normative-requirements-guidelines.md#dataset-entities), [Document Structure > Consistent Subsection Titles](../../../guidelines/contributors/editorial-guidelines.md#document-structure), [FOCUS-defined Directories](../../../guidelines/contributors/repository-naming-conventions.md#focus-defined-directories), [Key Modifications > Automatic Anchor Generation](../../../guidelines/contributors/markdownpp-guidelines.md#key-modifications)

| Field | Taken from |
| :--- | :--- |
| Where | `datasets/<folder>/dataset.md` |
| `id` | The `## Dataset ID` section |
| `display` | The `## Display Name` section |
| `anchor` | The H1 of `datasets/data_model.md`, then the file's H1 |

Checks: REG013 when the file has no Dataset ID section (the ID is then derived from the H1), REG014 when the H1 and the Display Name disagree, and REG016 when the folder is not named after the Dataset ID in lowercase.

```text
File: datasets/invoicedetail/dataset.md
# Invoice Detail

## Dataset ID

InvoiceDetail

## Display Name

Invoice Detail
Entries:
{"type": "ds", "id": "InvoiceDetail", "display": "Invoice Detail", "anchor": "datamodel.invoicedetail", "source": "datasets/invoicedetail/dataset.md", "aliases": []}
Findings: none
```

```text
File: datasets/invoicedetail/dataset.md
# Invoice Detail

The dataset has no ID or name section.
Entries:
{"type": "ds", "id": "InvoiceDetail", "display": "Invoice Detail", "anchor": "datamodel.invoicedetail", "source": "datasets/invoicedetail/dataset.md", "aliases": []}
Findings:
ERROR REG013 no "Dataset ID" section; ID derived from the H1
```

```text
File: datasets/invoicedetail/dataset.md
# Invoice Details

## Dataset ID

InvoiceDetail

## Display Name

Invoice Detail
Entries:
{"type": "ds", "id": "InvoiceDetail", "display": "Invoice Detail", "anchor": "datamodel.invoicedetails", "source": "datasets/invoicedetail/dataset.md", "aliases": []}
Findings:
WARN REG014 H1 "Invoice Details" differs from Display Name "Invoice Detail"
```

```text
File: datasets/invoice_detail/dataset.md
# Invoice Detail

## Dataset ID

InvoiceDetail

## Display Name

Invoice Detail
Entries:
{"type": "ds", "id": "InvoiceDetail", "display": "Invoice Detail", "anchor": "datamodel.invoicedetail", "source": "datasets/invoice_detail/dataset.md", "aliases": []}
Findings:
WARN REG016 folder name "invoice_detail" and ID InvoiceDetail disagree
```

### Columns

**Basis:** [Overview and Purpose > FOCUS columns](../../../guidelines/contributors/normative-requirements-guidelines.md#overview-and-purpose), [Dataset Column Entities](../../../guidelines/contributors/normative-requirements-guidelines.md#dataset-column-entities), [Cross-Dataset Column Definitions > Same Column Names Across Datasets](../../../guidelines/contributors/normative-requirements-guidelines.md#cross-dataset-column-definitions), [Entity and Glossary References > Entity ID Formatting](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Entity and Glossary References > Entity ID Case](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Entity and Glossary References > Display Names Formatting](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Document Structure > Consistent Subsection Order](../../../guidelines/contributors/editorial-guidelines.md#document-structure), [Column Examples](../../../guidelines/contributors/editorial-guidelines.md#column-examples), [FOCUS-defined Markdown and MarkdownPP files](../../../guidelines/contributors/repository-naming-conventions.md#focus-defined-markdown-and-markdownpp-files), [File-Level Header Structure](../../../guidelines/contributors/markdownpp-guidelines.md#file-level-header-structure)

| Field | Taken from |
| :--- | :--- |
| Where | `datasets/<folder>/columns/*.md` |
| `id` | The `## Column ID` section |
| `display` | The `## Display Name` section |
| `dataset` | The Dataset ID of `datasets/<folder>/dataset.md` |
| `anchor` | The dataset's anchor, then the file's H1 (not the Display Name) |

A column defined in several datasets has one entry per dataset, since each dataset defines it separately.

Checks: REG001 when the Column ID or Display Name section is missing (the column is skipped), REG002 when the H1 and the Display Name disagree, REG003 when the Column ID is not PascalCase, REG007 when the Content Constraints "Dataset" row does not name the folder's dataset, and REG016 when the file is not named after the Column ID in lowercase.

```text
File: datasets/costandusage/columns/billedcost.md
# Billed Cost

## Column ID

BilledCost

## Display Name

Billed Cost

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |
Entries:
{"type": "col", "id": "BilledCost", "display": "Billed Cost", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.billedcost", "source": "datasets/costandusage/columns/billedcost.md", "aliases": []}
Findings: none
```

```text
File: datasets/costandusage/columns/billedcost.md
# Billed Cost

## Column ID

BilledCost
Entries: none
Findings:
ERROR REG001 no Column ID or Display Name section; column skipped
```

```text
File: datasets/costandusage/columns/billedcost.md
# Billed Costs

## Column ID

BilledCost

## Display Name

Billed Cost

## Content Constraints

| Constraint | Value          |
| :--------- | :------------- |
| Dataset    | Invoice Detail |
Entries:
{"type": "col", "id": "BilledCost", "display": "Billed Cost", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.billedcosts", "source": "datasets/costandusage/columns/billedcost.md", "aliases": []}
Findings:
WARN REG002 H1 "Billed Costs" differs from Display Name "Billed Cost"
WARN REG007 Content Constraints Dataset is "Invoice Detail", but the file is in the "Cost and Usage" dataset folder
```

```text
File: datasets/costandusage/columns/billed_cost.md
# Billed Cost

## Column ID

billed_cost

## Display Name

Billed Cost

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |
Entries:
{"type": "col", "id": "billed_cost", "display": "Billed Cost", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.billedcost", "source": "datasets/costandusage/columns/billed_cost.md", "aliases": []}
Findings:
WARN REG003 Column ID "billed_cost" is not PascalCase
```

A Column ID that is not PascalCase is not checked against its file name (REG016), since no lowercase form is defined for it. This case shows the file name check:

```text
File: datasets/costandusage/columns/billed_cost.md
# Billed Cost

## Column ID

BilledCost

## Display Name

Billed Cost

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |
Entries:
{"type": "col", "id": "BilledCost", "display": "Billed Cost", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.billedcost", "source": "datasets/costandusage/columns/billed_cost.md", "aliases": []}
Findings:
WARN REG016 file name "billed_cost.md" and ID BilledCost disagree
```

### Allowed Values

**Basis:** [Entity and Glossary References > Column Values](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references). None in the guidelines for the Allowed Values section or its table.

| Field | Taken from |
| :--- | :--- |
| Where | The `## Allowed Values` table of a column file |
| `id` | The Column ID and the value, joined by a dot |
| `display` | The value in double quotes |
| `value` | The cell in the table's "Value" column, or in a column headed with the Display Name |
| `dataset`, `column` | The column's dataset and Column ID |
| `anchor` | The column's anchor |

Checks: REG004 when the table has neither a "Value" column nor one headed with the Display Name (no values are registered), and REG005 when a value is listed twice.

```text
File: datasets/costandusage/columns/chargecategory.md
# Charge Category

## Column ID

ChargeCategory

## Display Name

Charge Category

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |

## Allowed Values

| Value | Description |
| :---- | :---------- |
| Usage | Use.        |
| Tax   | Tax.        |
| Tax   | Again.      |
Entries:
{"type": "col", "id": "ChargeCategory", "display": "Charge Category", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.chargecategory", "source": "datasets/costandusage/columns/chargecategory.md", "aliases": []}
{"type": "val", "id": "ChargeCategory.Usage", "column": "ChargeCategory", "value": "Usage", "dataset": "CostAndUsage", "display": "\"Usage\"", "anchor": "datamodel.costandusage.chargecategory", "source": "datasets/costandusage/columns/chargecategory.md", "aliases": []}
{"type": "val", "id": "ChargeCategory.Tax", "column": "ChargeCategory", "value": "Tax", "dataset": "CostAndUsage", "display": "\"Tax\"", "anchor": "datamodel.costandusage.chargecategory", "source": "datasets/costandusage/columns/chargecategory.md", "aliases": []}
Findings:
WARN REG005 allowed value "Tax" is listed twice
```

```text
File: datasets/costandusage/columns/chargecategory.md
# Charge Category

## Column ID

ChargeCategory

## Display Name

Charge Category

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |

## Allowed Values

| Name  | Description |
| :---- | :---------- |
| Usage | Use.        |
Entries:
{"type": "col", "id": "ChargeCategory", "display": "Charge Category", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.chargecategory", "source": "datasets/costandusage/columns/chargecategory.md", "aliases": []}
Findings:
WARN REG004 Allowed Values table is headed "Name", "Description", not "Value" or "Charge Category"
```

### JSON Objects

**Basis:** [Overview and Purpose > FOCUS columns](../../../guidelines/contributors/normative-requirements-guidelines.md#overview-and-purpose), [Sub-Element Entities](../../../guidelines/contributors/normative-requirements-guidelines.md#sub-element-entities), [Working with Object Entity Types > Naming Convention](../../../guidelines/contributors/writing-requirements-model-guidelines.md#working-with-object-entity-types)

| Field | Taken from |
| :--- | :--- |
| Where | A column file with `### Object ID` and `### Object Display Name` sections (or `### Value ID` and `### Value Display Name`) |
| `id` | The `### Object ID` (or `### Value ID`) section |
| `display` | The `### Object Display Name` (or `### Value Display Name`) section |
| `dataset`, `column` | The column's dataset and Column ID |
| `anchor` | The column's anchor, then the Object Display Name |

The object is expected under a level-2 heading named by its Object Display Name, and its anchor assumes that heading. Objects take no aliases.

Checks: REG013 when only one of the two sections is present (no object is registered), and REG014 when there is no level-2 heading named by the object.

```text
File: datasets/costandusage/columns/contractapplied.md
# Contract Applied

## Contract Applied Object

The object's requirements.

### Object ID

ContractAppliedObject

### Object Display Name

Contract Applied Object

## Column ID

ContractApplied

## Display Name

Contract Applied

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |
Entries:
{"type": "col", "id": "ContractApplied", "display": "Contract Applied", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.contractapplied", "source": "datasets/costandusage/columns/contractapplied.md", "aliases": []}
{"type": "obj", "id": "ContractAppliedObject", "display": "Contract Applied Object", "dataset": "CostAndUsage", "column": "ContractApplied", "anchor": "datamodel.costandusage.contractapplied.contractappliedobject", "source": "datasets/costandusage/columns/contractapplied.md", "aliases": []}
Findings: none
```

```text
File: datasets/costandusage/columns/contractapplied.md
# Contract Applied

### Object ID

ContractAppliedObject

## Column ID

ContractApplied

## Display Name

Contract Applied

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |
Entries:
{"type": "col", "id": "ContractApplied", "display": "Contract Applied", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.contractapplied", "source": "datasets/costandusage/columns/contractapplied.md", "aliases": []}
Findings:
ERROR REG013 has "Object ID" or "Object Display Name" but not both
```

```text
File: datasets/costandusage/columns/contractapplied.md
# Contract Applied

### Object ID

ContractAppliedObject

### Object Display Name

Contract Applied Object

## Column ID

ContractApplied

## Display Name

Contract Applied

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |
Entries:
{"type": "col", "id": "ContractApplied", "display": "Contract Applied", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.contractapplied", "source": "datasets/costandusage/columns/contractapplied.md", "aliases": []}
{"type": "obj", "id": "ContractAppliedObject", "display": "Contract Applied Object", "dataset": "CostAndUsage", "column": "ContractApplied", "anchor": "datamodel.costandusage.contractapplied.contractappliedobject", "source": "datasets/costandusage/columns/contractapplied.md", "aliases": []}
Findings:
WARN REG014 no level-2 heading "Contract Applied Object" for ContractAppliedObject
```

### Attributes

**Basis:** [Overview and Purpose > FOCUS attributes](../../../guidelines/contributors/normative-requirements-guidelines.md#overview-and-purpose), [Entity and Glossary References > Entity ID Formatting](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Entity and Glossary References > Entity ID Case](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Entity and Glossary References > Display Names Formatting](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references), [Document Structure > Consistent Subsection Titles](../../../guidelines/contributors/editorial-guidelines.md#document-structure), [FOCUS-defined Markdown and MarkdownPP files](../../../guidelines/contributors/repository-naming-conventions.md#focus-defined-markdown-and-markdownpp-files)

| Field | Taken from |
| :--- | :--- |
| Where | Every `attributes/*.md` file except `attributes_overview.md` |
| `id` | The `## Attribute ID` section |
| `display` | The `## Attribute Name` section |
| `anchor` | The H1 of `attributes_overview.md`, then the file's H1 |

Checks: REG013 when the file has neither section (the ID is then derived from the H1) or only one of them, REG014 when the H1 and the Attribute Name disagree, and REG016 when the file is not named after the Attribute ID in lowercase.

```text
File: attributes/numericformat.md
# Numeric Format

## Attribute ID

NumericFormat

## Attribute Name

Numeric Format
Entries:
{"type": "attr", "id": "NumericFormat", "display": "Numeric Format", "anchor": "attributes.numericformat", "source": "attributes/numericformat.md", "aliases": []}
Findings: none
```

```text
File: attributes/numeric_format.md
# Numeric Format

## Attribute ID

NumericFormat

## Attribute Name

Numeric Format
Entries:
{"type": "attr", "id": "NumericFormat", "display": "Numeric Format", "anchor": "attributes.numericformat", "source": "attributes/numeric_format.md", "aliases": []}
Findings:
WARN REG016 file name "numeric_format.md" and ID NumericFormat disagree
```

### Operating Model Conditions

**Basis:** [Overview and Purpose > FOCUS Operating Model Conditions](../../../guidelines/contributors/normative-requirements-guidelines.md#overview-and-purpose), [Document Structure > Consistent Subsection Titles](../../../guidelines/contributors/editorial-guidelines.md#document-structure), [FOCUS-defined Markdown and MarkdownPP files](../../../guidelines/contributors/repository-naming-conventions.md#focus-defined-markdown-and-markdownpp-files)

| Field | Taken from |
| :--- | :--- |
| Where | Every `operating_model_conditions/*.md` file except `operating_model_conditions_overview.md` |
| `id` | The `## Operating Model Condition ID` section |
| `display` | The `## Display Name` section |
| `anchor` | The H1 of `operating_model_conditions_overview.md`, then the file's H1 |

Checks: the same as for attributes (REG013, REG014, REG016).

```text
File: operating_model_conditions/includesregions.md
# Includes Regions

## Operating Model Condition ID

IncludesRegions

## Display Name

Includes Regions
Entries:
{"type": "omc", "id": "IncludesRegions", "display": "Includes Regions", "anchor": "operatingmodelconditions.includesregions", "source": "operating_model_conditions/includesregions.md", "aliases": []}
Findings: none
```

```text
File: operating_model_conditions/includesregions.md
# Includes Regions

## Operating Model Condition ID

IncludesRegions
Entries:
{"type": "omc", "id": "IncludesRegions", "display": "Includes Regions", "anchor": "operatingmodelconditions.includesregions", "source": "operating_model_conditions/includesregions.md", "aliases": []}
Findings:
ERROR REG013 has "Operating Model Condition ID" or "Display Name" but not both
ERROR REG013 no "Operating Model Condition ID" section; ID derived from the H1
```

A file with only one of the two sections is not skipped. As with a file that has neither, its ID is derived from the H1 and its name is the H1, so both findings are reported.

### JSON Schemas

**Basis:** [Working with Schema Entity Types > Naming Convention](../../../guidelines/contributors/writing-requirements-model-guidelines.md#working-with-schema-entity-types), [Key Modifications > Automatic Anchor Generation](../../../guidelines/contributors/markdownpp-guidelines.md#key-modifications). None in the guidelines for where schemas are defined, or for deriving their ID from a heading.

| Field | Taken from |
| :--- | :--- |
| Where | Each level-3 heading in `schemas/schemas.mdpp` |
| `id` | The heading, with each word capitalized and spaces removed |
| `display` | The heading |
| `anchor` | The H1 of `schemas.mdpp`, then the level-2 heading above it (the dataset), then the heading |

Schemas have no ID section, so their ID is derived from the heading. Checks: REG016 when the JSON file the heading includes (`!INCLUDECODE`) is not named after the schema ID in lowercase.

```text
File: schemas/schemas.mdpp
# Schemas

## Cost and Usage

### Allocated Method Details Object Schema

!INCLUDECODE "schemas/datasets/costandusage/allocatedmethoddetailsobjectschema.json" (json)
Entries:
{"type": "schema", "id": "AllocatedMethodDetailsObjectSchema", "display": "Allocated Method Details Object Schema", "anchor": "schemas.costandusage.allocatedmethoddetailsobjectschema", "source": "schemas/schemas.mdpp", "aliases": []}
Findings: none
```

```text
File: schemas/schemas.mdpp
# Schemas

## Cost and Usage

### Allocated Method Details Object Schema

!INCLUDECODE "schemas/datasets/costandusage/allocated_method_details.json" (json)
Entries:
{"type": "schema", "id": "AllocatedMethodDetailsObjectSchema", "display": "Allocated Method Details Object Schema", "anchor": "schemas.costandusage.allocatedmethoddetailsobjectschema", "source": "schemas/schemas.mdpp", "aliases": []}
Findings:
WARN REG016 file name "allocated_method_details.json" and ID AllocatedMethodDetailsObjectSchema disagree
```

### Metadata

**Basis:** [Document Structure > Consistent Subsection Titles](../../../guidelines/contributors/editorial-guidelines.md#document-structure), [FOCUS-defined Directories](../../../guidelines/contributors/repository-naming-conventions.md#focus-defined-directories), [FOCUS-defined Markdown and MarkdownPP files](../../../guidelines/contributors/repository-naming-conventions.md#focus-defined-markdown-and-markdownpp-files). None in the guidelines for metadata collections or the Metadata ID and Metadata Name sections.

| Field | Taken from |
| :--- | :--- |
| Where | Every file under `metadata/` with `## Metadata ID` and `## Metadata Name` sections |
| `id` | The `## Metadata ID` section |
| `display` | The `## Metadata Name` section |
| `collection` | The Metadata ID of the `*_overview.md` file in the same folder; absent for files directly under `metadata/` |
| `anchor` | The H1s of the overview files of each folder down from `metadata/`, then the file's H1 |

Each folder under `metadata/` is a collection, defined by its `*_overview.md` file. A file without the two sections is not an entity. The same Metadata ID may appear in several collections.

Checks: REG013 when only one of the two sections is present, REG014 when the H1 and the Metadata Name disagree, and REG016 when a field's file, or a collection's folder, is not named after its Metadata ID in lowercase.

```text
File: metadata/datagenerator/datagenerator_overview.md
# Data Generator

## Metadata ID

DataGenerator

## Metadata Name

Data Generator
File: metadata/datagenerator/datageneratorid.md
# Data Generator ID

## Metadata ID

DataGeneratorId

## Metadata Name

Data Generator ID
File: metadata/focusversion.md
# FOCUS Version

## Metadata ID

FocusVersion

## Metadata Name

FOCUS Version
Entries:
{"type": "meta", "id": "DataGenerator", "display": "Data Generator", "anchor": "metadata.datagenerator", "source": "metadata/datagenerator/datagenerator_overview.md", "aliases": []}
{"type": "meta", "id": "DataGeneratorId", "display": "Data Generator ID", "anchor": "metadata.datagenerator.datageneratorid", "source": "metadata/datagenerator/datageneratorid.md", "aliases": [], "collection": "DataGenerator"}
{"type": "meta", "id": "FocusVersion", "display": "FOCUS Version", "anchor": "metadata.focusversion", "source": "metadata/focusversion.md", "aliases": []}
Findings: none
```

### Glossary Terms

**Basis:** [Entity and Glossary References > Glossary Links](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references). None in the guidelines for the format of a glossary entry or how its key is formed.

| Field | Taken from |
| :--- | :--- |
| Where | Each line of `glossary.md` that starts with `<a name="glossary:<key>"><b><Term></b></a>` |
| `id` | The key |
| `display` | The term |
| `anchor` | `glossary:` and the key |
| `source` | `glossary.md#glossary:` and the key |
| `aliases` | The list under the key in the `aliases:` front matter of `glossary.md` |

Checks: REG010 when a line starts an anchor to `glossary:` but does not have that form (the term is not registered), REG006 when the key is not the term in lowercase with words joined by hyphens (a trailing acronym in parentheses is left out), and REG011 when the front matter gives aliases for a key with no entry.

```text
File: glossary.md
---
aliases:
  charge: [charged item]
  chargeback: [recharge]
---

# Glossary

<a name="glossary:charge"><b>Charge</b></a>

A row in a FOCUS dataset.

<a name="glossary:cloud-service-provider"><b>Cloud Service Provider (CSP)</b></a>

A provider.

<a name="glossary:pascalcase"><b>Pascal Case</b></a>

A naming convention.

<a name="glossary:sku">SKU</a>
Entries:
{"type": "term", "id": "charge", "display": "Charge", "anchor": "glossary:charge", "source": "glossary.md#glossary:charge", "aliases": ["charged item"]}
{"type": "term", "id": "cloud-service-provider", "display": "Cloud Service Provider (CSP)", "anchor": "glossary:cloud-service-provider", "source": "glossary.md#glossary:cloud-service-provider", "aliases": []}
{"type": "term", "id": "pascalcase", "display": "Pascal Case", "anchor": "glossary:pascalcase", "source": "glossary.md#glossary:pascalcase", "aliases": []}
Findings:
WARN REG006 key "pascalcase" and term "Pascal Case" disagree (the term gives "pascal-case")
ERROR REG010 line 21: malformed glossary anchor
WARN REG011 aliases given for unknown glossary key "chargeback"
```

## Checks Across Entities

### Names and Aliases

**Basis:** [Semantic Tags > Tag Text](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags), [Semantic Tags > Front Matter](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags)

A tag whose text is an entity's ID or name identifies the entity by its kind alone, so each name (Display Name or alias, ignoring case) must name one entity of each kind. Allowed values are not compared, and a column that several datasets define shares its name by design.

Checks: REG008 when a name names two entities of the same kind, and REG009 (information) when it names entities of different kinds, so tags with that text must state the kind.

```text
File: attributes/numericformat.md
# Numeric Format

## Attribute ID

NumericFormat

## Attribute Name

Numeric Format
File: attributes/numberformat.md
---
aliases: [numeric format]
---

# Number Format

## Attribute ID

NumberFormat

## Attribute Name

Number Format
File: glossary.md
# Glossary

<a name="glossary:number-format"><b>Number Format</b></a>
Entries:
{"type": "attr", "id": "NumericFormat", "display": "Numeric Format", "anchor": "attributes.numericformat", "source": "attributes/numericformat.md", "aliases": []}
{"type": "attr", "id": "NumberFormat", "display": "Number Format", "anchor": "attributes.numberformat", "source": "attributes/numberformat.md", "aliases": ["numeric format"]}
{"type": "term", "id": "number-format", "display": "Number Format", "anchor": "glossary:number-format", "source": "glossary.md#glossary:number-format", "aliases": []}
Findings:
INFO REG009 "number format" is shared by attr NumberFormat, term number-format
ERROR REG008 "numeric format" names several attr entities: NumberFormat, NumericFormat
```

### Front Matter

**Basis:** [Semantic Tags > Front Matter](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags), [Semantic Tags > Datasets](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags)

A defining file's front matter may hold `aliases:`, `dataset:`, and `semantic:`. Files under `datasets/` take their dataset from their location.

Checks: REG011 for any other key in a defining file, and REG012 when a file under `datasets/` declares a dataset.

```text
File: attributes/numericformat.md
---
title: Numeric Format
---

# Numeric Format

## Attribute ID

NumericFormat

## Attribute Name

Numeric Format
File: datasets/costandusage/columns/billedcost.md
---
dataset: CostAndUsage
---

# Billed Cost

## Column ID

BilledCost

## Display Name

Billed Cost

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |
Entries:
{"type": "attr", "id": "NumericFormat", "display": "Numeric Format", "anchor": "attributes.numericformat", "source": "attributes/numericformat.md", "aliases": []}
{"type": "col", "id": "BilledCost", "display": "Billed Cost", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.billedcost", "source": "datasets/costandusage/columns/billedcost.md", "aliases": []}
Findings:
WARN REG011 unknown front matter key "title"
WARN REG012 files under datasets/ take their dataset from their location
```

### Requirements Model

**Basis:** [Folder structure](../../../guidelines/contributors/writing-requirements-model-guidelines.md#folder-structure), [Other File Types](../../../guidelines/contributors/repository-naming-conventions.md#other-file-types)

Run only with `make check-requirements-model` (or `--rm-release latest`), before a Requirements Model release. Each column, dataset, attribute, operating model condition, and JSON object is expected to have a rule file under `requirements_model/releases/latest/model_rules/`, named after its ID in lowercase: `attributes/<id>.json`, `conditions/<id>.json`, and, under `datasets/<dataset folder>/`, `<id>.json` for the dataset, `columns/<id>.json`, and `objects/<id>.json`. The rules in the file give the entity's EntityId and EntityName. A rule file whose rules all have Status "Removed" is history and needs no entity. Metadata and schemas have no rule files.

Checks: REG017 for an entity with no rule file, an active rule file with no entity, or a rule EntityId or EntityName that disagrees with the specification.

```text
File: datasets/costandusage/columns/billedcost.md
# Billed Cost

## Column ID

BilledCost

## Display Name

Billed Cost

## Content Constraints

| Constraint | Value                                     |
| :--------- | :---------------------------------------- |
| Dataset    | [Cost and Usage](#datamodel.costandusage) |
File: requirements_model/releases/latest/model_rules/datasets/costandusage/costandusage.json
{"CAU-D-001-M": {"EntityId": "CostAndUsage", "EntityName": "Cost and Usage"}}
File: requirements_model/releases/latest/model_rules/datasets/costandusage/columns/billedcost.json
{"BilledCost-C-001-M": {"EntityId": "BilledCost", "EntityName": "Billed Costs"}}
File: requirements_model/releases/latest/model_rules/attributes/numericformat.json
{"NumericFormat-A-001-M": {"EntityId": "NumericFormat", "EntityType": "Attribute"}}
File: requirements_model/releases/latest/model_rules/attributes/oldformat.json
{"OldFormat-A-001-M": {"EntityId": "OldFormat", "Status": "Removed"}}
Entries:
{"type": "col", "id": "BilledCost", "display": "Billed Cost", "dataset": "CostAndUsage", "anchor": "datamodel.costandusage.billedcost", "source": "datasets/costandusage/columns/billedcost.md", "aliases": []}
Findings:
WARN REG017 active rule file for Attribute "NumericFormat" matches no entity in the specification
WARN REG017 rule EntityName "Billed Costs" and specification name "Billed Cost"
```

## Guideline Sections

Each guideline section a rule cites, the rules that cite it (separated by semicolons), and a fingerprint of its text. A section is a heading, or an item under it: a bold label in a list or paragraph. When a test reports that a fingerprint changed, read the section, check the rules that cite it, update them and their cases where the section now says something different, and then update the fingerprint. `python3 tests/test_registry_rules.py` prints the current table.

| Guideline | Section | Cited by | Fingerprint |
| :--- | :--- | :--- | :--- |
| `editorial-guidelines.md` | Column Examples | Columns | `9c04c229429b` |
| `editorial-guidelines.md` | Document Structure > Consistent Subsection Order | Columns | `8dce7f23d1d6` |
| `editorial-guidelines.md` | Document Structure > Consistent Subsection Titles | Datasets; Attributes; Operating Model Conditions; Metadata | `c910eb977165` |
| `editorial-guidelines.md` | Entity and Glossary References > Column Values | Allowed Values | `f88ebc8be801` |
| `editorial-guidelines.md` | Entity and Glossary References > Display Names Formatting | Columns; Attributes | `c2cc16ddc187` |
| `editorial-guidelines.md` | Entity and Glossary References > Entity ID Case | Columns; Attributes | `00e0d0053f48` |
| `editorial-guidelines.md` | Entity and Glossary References > Entity ID Formatting | Columns; Attributes | `06337462c8ed` |
| `editorial-guidelines.md` | Entity and Glossary References > Glossary Links | Glossary Terms | `c98fe83fa2ac` |
| `editorial-guidelines.md` | Semantic Tags > Datasets | Front Matter | `eb6aba9247a4` |
| `editorial-guidelines.md` | Semantic Tags > Front Matter | Names and Aliases; Front Matter | `137049e83ecd` |
| `editorial-guidelines.md` | Semantic Tags > Tag Text | Names and Aliases | `04ed238cd9e1` |
| `markdownpp-guidelines.md` | File-Level Header Structure | Columns | `e9df172c7212` |
| `markdownpp-guidelines.md` | Key Modifications > Automatic Anchor Generation | Datasets; JSON Schemas | `4cfc08ad3fb6` |
| `normative-requirements-guidelines.md` | Cross-Dataset Column Definitions > Same Column Names Across Datasets | Columns | `fb22cfd8a208` |
| `normative-requirements-guidelines.md` | Dataset Column Entities | Columns | `23b6ba57d72f` |
| `normative-requirements-guidelines.md` | Dataset Entities | Datasets | `3bcb716e2d0b` |
| `normative-requirements-guidelines.md` | Overview and Purpose > FOCUS Operating Model Conditions | Operating Model Conditions | `593137f510a0` |
| `normative-requirements-guidelines.md` | Overview and Purpose > FOCUS attributes | Attributes | `0c36b869f455` |
| `normative-requirements-guidelines.md` | Overview and Purpose > FOCUS columns | Columns; JSON Objects | `f6e054161f90` |
| `normative-requirements-guidelines.md` | Overview and Purpose > FOCUS datasets | Datasets | `a8d17f80e452` |
| `normative-requirements-guidelines.md` | Sub-Element Entities | JSON Objects | `0a2c10c27e7c` |
| `repository-naming-conventions.md` | FOCUS-defined Directories | Datasets; Metadata | `6e622c31e65d` |
| `repository-naming-conventions.md` | FOCUS-defined Markdown and MarkdownPP files | Columns; Attributes; Operating Model Conditions; Metadata | `fdc57134343f` |
| `repository-naming-conventions.md` | Other File Types | Requirements Model | `165a0125218b` |
| `writing-requirements-model-guidelines.md` | Folder structure | Requirements Model | `30307f29fc29` |
| `writing-requirements-model-guidelines.md` | Working with Object Entity Types > Naming Convention | JSON Objects | `c7c5de4cd00f` |
| `writing-requirements-model-guidelines.md` | Working with Schema Entity Types > Naming Convention | JSON Schemas | `952343beb16a` |

## What the Guidelines Do Not State

The registry relies on this structure, and no guideline states it. Each item is existing practice in the specification source:

* A dataset is defined by `datasets/<folder>/dataset.md`, and its columns by the files in `datasets/<folder>/columns/`.
* The titles of the ID and name sections for each kind: Dataset ID and Display Name, Column ID and Display Name, Attribute ID and Attribute Name, Operating Model Condition ID and Display Name, Metadata ID and Metadata Name, and Object ID and Object Display Name (or Value ID and Value Display Name). Document Structure asks for consistent subsection titles for each entity type without naming them, and its example order says "Entity ID, Display Name".
* An Allowed Values section holds a table whose "Value" column lists the values.
* A column's Content Constraints table has a "Dataset" row that names its dataset.
* A JSON object is defined in its column's file, under a level-2 heading named by the object, with level-3 Object ID and Object Display Name sections.
* A JSON schema is a level-3 heading in `schemas/schemas.mdpp`, under a level-2 heading for its dataset, and has no ID section.
* Each folder under `metadata/` is a collection defined by its `*_overview.md` file.
* A glossary entry is a line `<a name="glossary:<key>"><b><Term></b></a>`, and its key is the term in lowercase with words joined by hyphens.

## Where the Rules and the Guidelines Differ

These are inconsistencies to resolve, either in the rules or in the guidelines:

* The Requirements Model guidelines list rule folders for attributes and datasets, but not `model_rules/conditions/`, which the Requirements Model has and REG017 expects.
* The Requirements Model guidelines name the dataset rule folder `datasets/<dataset_id>/`. The Requirements Model's folders, and REG017, use the dataset's folder name in the specification (e.g., `cost_and_usage`).
* The Repository Naming Conventions name files that define FOCUS entities after the entity ID in lowercase, for Markdown files and Requirements Model rule files. They ask for kebab-case for other JSON files. REG016 expects a schema's JSON file to be named after the schema ID in lowercase.
