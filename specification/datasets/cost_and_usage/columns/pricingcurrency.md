# Pricing Currency

Pricing Currency is the [*national*](#glossary:national-currency) or [*consumption currency*](#glossary:consumption-currency) denomination that a [*resource*](#glossary:resource) or [*service*](#glossary:service) was priced in. Pricing Currency is commonly used in scenarios where different currencies are used for pricing and billing.

## Requirements

PricingCurrency MUST adhere to the following requirements:

* PricingCurrency MUST be of type String.
* PricingCurrency MUST conform to [StringHandling](#attributes.stringhandling) requirements.
* PricingCurrency MUST conform to [CurrencyFormat](#attributes.currencyformat) requirements.
* PricingCurrency MUST NOT be null.
* PricingCurrency MUST represent a *national currency* or a *consumption currency*.
* PricingCurrency documentation MUST adhere to the following requirements:
  * PricingCurrency documentation MUST specify how to determine whether a value represents a *national currency*.
  * PricingCurrency documentation MUST be accessible to practitioners.

## Column ID

PricingCurrency

## Display Name

Pricing Currency

## Description

The *national* or *consumption currency* denomination that a *resource* or *service* was priced in.

## Content Constraints

| Constraint                 | Value                                         |
| :------------------------- | :-------------------------------------------- |
| Dataset                    | [Cost and Usage](#datamodel.costandusage)     |
| Operating model conditions | [Includes Pricing and Billing Currency Differences](#operatingmodelconditions.includespricingandbillingcurrencydifferences) |
| Column type                | Dimension                                     |
| Feature level              | Conditional                                   |
| Allows nulls               | False                                         |
| Data type                  | String                                        |
| Value format               | [Currency Format](#attributes.currencyformat) |

## Version Introduced

GA: 1.2
