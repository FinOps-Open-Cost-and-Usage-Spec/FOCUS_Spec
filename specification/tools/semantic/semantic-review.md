# Semantic Review

The semantic review is part of step 2 of the [Conversion Process](conversion-rules.md#conversion-process). After the heuristic rules have proposed their tags, a reviewer reads each file for meaning and reports tags that are wrong in context and entity references no rule can find. The conversion rules match patterns. The semantic review decides what each word means in its sentence.

An agent can do the first pass: these instructions are written so that they can be given to one as they are. A person decides every finding, and the kind is set to `reviewed` only after that. The [AI Usage Guidelines](../../../guidelines/contributors/ai-usage-guidelines.md) apply: the agent proposes, and the person who sets `reviewed` is accountable for the result.

## Scope

Review one file at a time, with its `semantic:` front matter, after `convert_all.sh --heuristic` has run on it. For each tag kind being moved to `reviewed`, read every sentence of the file, including notes, examples in prose, and Content Constraints tables. Skip what the tags never cover: headings, code spans and blocks, raw HTML, front matter, and the ID and name sections that define an entity (e.g., Column ID, Display Name).

Use the entity registry (`tools/semantic/build/registry.json` after `convert_all.sh`) to check what each ID, Display Name, value, and glossary term names. For how a reference is written, follow [Semantic Tags](../../../guidelines/contributors/editorial-guidelines.md#semantic-tags) and [Entity and Glossary References](../../../guidelines/contributors/editorial-guidelines.md#entity-and-glossary-references) in the Editorial Guidelines.

## What to Look For

### Mistagged

A tag whose entity is not what the sentence means:

* **Not a reference:** the words are ordinary language that happens to match an entity (e.g., "Tags are key-value pairs." where "Tags" means labels in general, or *charge* written in italics for emphasis).
* **Wrong kind:** the words name an entity of another kind (e.g., a dataset name tagged as a column, or a term tagged as a metadata field).
* **Wrong entity:** the Tag Text or the target names a different entity than the sentence means. The resolver reports some of these (FOCUS011, e.g., link text "Contract Commitment Period Start" pointing to ContractPeriodStart), but not when the text and the target agree and are both wrong.
* **Wrong dataset or column:** a column tag that resolves in a dataset the sentence is not about, or a value tag attributed to a column other than the one the sentence compares.
* **Redundant `{.link}`:** a repeated link kept by the conversion that adds nothing where it is. Report it, so the person can remove `{.link}` or keep it.

### Untagged

A reference to an entity, of a kind being reviewed, that is not a tag:

* **Paraphrases and partial names:** the sentence means an entity without its exact name (e.g., "the billed amount" for BilledCost, or "the category" for ChargeCategory). Tag it with an Explicit ID when the words name the entity clearly enough for a reader; otherwise, report it as a wording finding.
* **Plurals and inflections** the rules do not form (e.g., irregular plurals).
* **Glossary concepts without italics:** a glossary term used in its defined sense, written as plain text.
* **Values without their column nearby:** an allowed value of a column named earlier in the paragraph or in a table header.
* **Names not written exactly:** a Display Name or ID with a different spacing, case, or spelling.

### Wording a Tag Exposes

Some problems are in the text, not the tag. Report them as wording findings, for the person to fix or to leave:

* An ID or name that no entity has (e.g., "AllocationMethod", where the column is AllocatedMethodId).
* A Display Name in a requirement, where normative text uses the entity's ID.
* A requirement that mixes IDs and Display Names.

## What Not to Report

* Whether a link is the first occurrence: the build decides that.
* Formatting the build applies: italics for glossary terms, and links.
* Text outside the kinds being reviewed. Note it only when it would change a decision for a reviewed kind.
* Editorial issues unrelated to entity references. Those belong in a normal review.

## Findings

Report each finding on its own line, in this form, so that a person can decide it and the PR can record the decision:

```text
<file>:<line>: <category>: "<text as written>" -> <proposed change>; <reason>
```

```text
supported_features/sample.md:12: not a reference: "[Tags](#col:CostAndUsage.Tags)" -> "Tags"; means labels in general, not the column
datasets/cost_and_usage/columns/billedcost.md:20: untagged: "the billed amount" -> "[billed amount](#col:BilledCost)"; the sentence defines the column's value
```

The categories are the headings above: not a reference, wrong kind, wrong entity, wrong dataset or column, redundant `{.link}`, untagged, and wording.

## Deciding the Findings

The person reviewing the PR accepts or rejects each finding, and accepts or reverts each heuristic proposal in the diff. Then, for each reviewed kind, they set it to `reviewed` in the file's `semantic:` front matter. The PR description states that the semantic review was done, by whom or by which agent, and lists the findings that were rejected, with the reason. A later review of the same text can then skip the findings that were rejected.
