# SKU Price Last Updated

SKU Price Last Updated is the timestamp when the [SKU Price](#datamodel.skuprice) record was last updated. This timestamp helps FinOps practitioners ensure that they are working with the most current version of a rate card record, particularly if corrections or metadata updates have been applied to the record after its initial creation.

## Requirements

SkuPriceLastUpdated MUST adhere to the following requirements:

* SkuPriceLastUpdated MUST be of type Date/Time.
* SkuPriceLastUpdated MUST conform to [DateTimeFormat](#attributes.date/timeformat) requirements.
* SkuPriceLastUpdated MUST NOT be null.
* SkuPriceLastUpdated MUST represent the most recent moment in time when any column value of the *SKU Price* record was created or modified.
* SkuPriceLastUpdated MUST NOT change when no column value of the *SKU Price* record changed.
* SkuPriceLastUpdated MUST NOT change when only the representation of a column value differs (e.g., number formatting).
* SkuPriceLastUpdated MUST be greater than or equal to [SkuPriceCreated](#datamodel.skuprice.skupricecreated).

## Implementation Guidance

A column value changes when the value it represents differs from the record's previous value. Re-generating or re-loading a catalog with identical values, or a difference only in representation (number formatting or precision that does not change the value, or ordering of keys within a structured value), is not a change. Adding, removing, or changing a value in any column, including descriptive columns and keys within a structured value, is a change. This lets practitioners rely on SKU Price Last Updated as a change signal without false positives from re-issued rows.

SKU Price Last Updated reflects when the SKU Price record was last modified and may be later than SKU Price Effective End, because corrections to a record's descriptive or pricing properties can be applied to a retired rate after its effective window has closed. Practitioners reconstructing price history should key on SKU Price Effective Start and SKU Price Effective End rather than on the record audit timestamps.

## Column ID

SkuPriceLastUpdated

## Display Name

SKU Price Last Updated

## Description

The timestamp when the SKU Price record was last updated.

## Content Constraints

| Constraint                 | Value                                                |
| :------------------------- | :--------------------------------------------------- |
| Dataset                    | [SKU Price](#datamodel.skuprice)                     |
| Operating Model Conditions | Not applicable                                       |
| Column type                | Dimension                                            |
| Feature level              | Mandatory                                            |
| Allows nulls               | False                                                |
| Data type                  | Date/Time                                            |
| Value format               | [Date/Time Format](#attributes.date/timeformat)      |

## Version Introduced

Preview: 1.5
