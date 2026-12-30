# Account Structures

## Description

Different [*service providers*](#glossary:service-provider) have different account constructs that FinOps [*practitioners*](#glossary:practitioner) use for allocation, reporting, and more. Organizations may have one or many accounts within one or more *service providers* and FinOps *practitioners* may need to review the cost broken down by each account. FOCUS has two types of accounts: a [*billing account*](#glossary:billing-account) and a [*sub account*](#glossary:sub-account).

A *billing account* is the account where [*invoices*](#glossary:invoice) are generated. Each *billing account* can have one or more *sub accounts*, which can be used for deploying and managing [*resources*](#glossary:resource) and [*services*](#glossary:service). Billing and sub accounts are often used to facilitate allocation strategies and FinOps *practitioners* must be able to break costs down by billing and sub account to facilitate FinOps scenarios like chargeback and budgeting.

## Directly Dependent Columns

* BillingAccountId
* BillingAccountName
* BillingAccountType
* SubAccountId
* SubAccountName
* SubAccountType

## Supporting Columns

* BilledCost
* BillingCurrency

## Example SQL Query

```sql
SELECT
  BillingAccountId,
  BillingAccountName,
  BillingAccountType,
  SubAccountId,
  SubAccountName,
  SubAccountType,
  BillingCurrency,
  SUM(BilledCost)
FROM CostAndUsage
WHERE BillingPeriodStart >= ? AND BillingPeriodEnd <= ?
GROUP BY
  BillingAccountId,
  BillingAccountName,
  BillingAccountType,
  SubAccountId,
  SubAccountName,
  SubAccountType,
  BillingCurrency
```

## Version Introduced

Preview: 0.5 · GA: 1.0
