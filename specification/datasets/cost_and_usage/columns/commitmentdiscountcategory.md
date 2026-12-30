# Commitment Discount Category

Commitment Discount Category indicates whether the [*commitment discount*](#glossary:commitment-discount) identified in the [Commitment Discount ID](#datamodel.costandusage.commitmentdiscountid) column is based on usage quantity or cost (aka "spend"). The Commitment Discount Category column is only applicable to *commitment discounts* and not [*negotiated discounts*](#glossary:negotiated-discount).

## Requirements

CommitmentDiscountCategory MUST adhere to the following requirements:

* CommitmentDiscountCategory MUST be of type String.
* CommitmentDiscountCategory MUST adhere to the following nullability requirements:
  * CommitmentDiscountCategory MUST be null when CommitmentDiscountId is null.
  * CommitmentDiscountCategory MUST NOT be null when CommitmentDiscountId is not null.
* CommitmentDiscountCategory MUST be one of the allowed values when CommitmentDiscountCategory is not null.

## Allowed Values

| Value   | Description                                                              |
|:--------|:-------------------------------------------------------------------------|
| Spend   | Commitment discounts that require a predetermined amount of spend. |
| Usage   | Commitment discounts that require a predetermined amount of usage. |

## Column ID

CommitmentDiscountCategory

## Display Name

Commitment Discount Category

## Description

Indicates whether the *commitment discount* identified in the Commitment Discount ID column is based on usage quantity or cost (aka "spend").

## Content Constraints

| Constraint                 | Value                                     |
| :------------------------- | :---------------------------------------- |
| Dataset                    | [Cost and Usage](#datamodel.costandusage) |
| Operating model conditions | [Includes Commitment Discounts](#operatingmodelconditions.includescommitmentdiscounts) |
| Column type                | Dimension                                 |
| Feature level              | Conditional                               |
| Allows nulls               | True                                      |
| Data type                  | String                                    |
| Value format               | Allowed values                            |

## Version Introduced

Preview: 1.0-preview · GA: 1.0
