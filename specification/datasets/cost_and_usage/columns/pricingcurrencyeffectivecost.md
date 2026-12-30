# Pricing Currency Effective Cost

Pricing Currency Effective Cost represents the [Pricing Currency](#datamodel.costandusage.pricingcurrency)-denominated equivalent of [Effective Cost](#datamodel.costandusage.effectivecost). It reflects the cost of a [*charge*](#glossary:charge) based on the [*resources*](#glossary:resource) used, [*services*](#glossary:service) used, or [*contract commitments*](#glossary:contract-commitment) recognized in a given [*charge period*](#glossary:chargeperiod).

Pricing Currency Effective Cost applies the same pricing adjustments, amortizations, and exclusions as Effective Cost, before any currency exchange rate conversion between the Pricing Currency and the [Billing Currency](#datamodel.costandusage.billingcurrency). This column provides practitioners with a standardized baseline, allowing them to view costs in a uniform currency before converting from a [*consumption currency*](#glossary:consumption-currency) to a [*national currency*](#glossary:national-currency) (e.g., platform credits to USD) or from one national currency to another (e.g., EUR to USD).

Pricing Currency Effective Cost is commonly used to support FinOps activities, including [*accrual-based*](#glossary:accrual-based-accounting) reporting, forecasting, and cost allocation when pricing and billing use different currencies.

## Requirements

PricingCurrencyEffectiveCost MUST adhere to the following requirements:

* PricingCurrencyEffectiveCost MUST be of type Decimal.
* PricingCurrencyEffectiveCost MUST conform to [NumericFormat](#attributes.numericformat) requirements.
* PricingCurrencyEffectiveCost MUST NOT be null.
* PricingCurrencyEffectiveCost MUST be denominated in the PricingCurrency.
* PricingCurrencyEffectiveCost MUST be the PricingCurrency-denominated equivalent of EffectiveCost, before any currency exchange rate conversion.

## Column ID

PricingCurrencyEffectiveCost

## Display Name

Pricing Currency Effective Cost

## Description

The Pricing Currency-denominated equivalent of Effective Cost, representing the cost of a *charge* based on the *resources* used, *services* used, or *contract commitments* recognized in a given *charge period*.

## Content Constraints

| Constraint                 | Value                                       |
| :------------------------- | :------------------------------------------ |
| Dataset                    | [Cost and Usage](#datamodel.costandusage)   |
| Operating model conditions |                                             |
| ├─ Must                    | [Includes Consumption Currency](#operatingmodelconditions.includesconsumptioncurrency) |
| └─ Should                  | [Includes Pricing and Billing Currency Differences](#operatingmodelconditions.includespricingandbillingcurrencydifferences) |
| Column type                | Metric                                      |
| Feature level              | Conditional                                 |
| Allows nulls               | False                                       |
| Data type                  | Decimal                                     |
| Value format               | [Numeric Format](#attributes.numericformat) |
| Number range               | Any valid decimal value                     |

## Version Introduced

GA: 1.2
