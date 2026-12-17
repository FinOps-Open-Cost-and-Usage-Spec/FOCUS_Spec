# SKU Price Details

SKU Price Details represent a list of [*SKU Price*](#glossary:sku-price) properties (key-value pairs) associated with a specific [SKU Price ID](#datamodel.costandusage.skupriceid). These properties include qualitative and quantitative properties of a [*SKU*](#glossary:sku) (e.g., functionality and technical specifications), along with core stable pricing properties (e.g., pricing [*periods*](#glossary:period) and tiers).

SKU Price Details exclude dynamic or negotiable pricing elements such as unit price amounts, currency, [*foreign exchange*](#glossary:foreign-exchange) rates, effective dates, contract or account identifiers, and negotiated discounts. However, modifications to the pricing structure itself (such as a negotiated tier configuration) are included.

The composition of properties associated with a specific *SKU Price* may differ across service providers and across *SKUs* within the same service provider. However, the exclusion of dynamic or negotiable pricing elements should ensure that all [*charges*](#glossary:charge) with the same SKU Price ID share the same SKU Price Details, i.e., that SKU Price Details remains consistent across different [*billing periods*](#glossary:billing-period) and [*billing accounts*](#glossary:billing-account) within a service provider.

SKU Price Details helps practitioners understand and distinguish *SKU Prices*, each identified by a SKU Price ID and associated with a used or purchased [*resource*](#glossary:resource) or [*service*](#glossary:service). It can also help determine the quantity of units for a property when it holds a numeric value (e.g., CoreCount), even when its unit differs from the one in which the *SKU* is priced and charged, thus supporting FinOps capabilities such as unit economics. Additionally, the SKU Price Details may be used to analyze costs based on pricing properties such as *periods* and tiers.

## Requirements

SkuPriceDetails MUST adhere to the following requirements:

* SkuPriceDetails MUST be of type JSON Object (serialized as a String where necessary).
* SkuPriceDetails MUST conform to [StringHandling](#attributes.stringhandling) requirements.
* SkuPriceDetails MUST conform to [KeyValueFormat](#attributes.key-valueformat) requirements.
* SkuPriceDetails property keys SHOULD conform to [*PascalCase*](#glossary:pascalcase) format.
* SkuPriceDetails MUST adhere to the following nullability requirements:
  * SkuPriceDetails MUST be null when SkuPriceId is null.
  * SkuPriceDetails MAY be null when SkuPriceId is not null.
* When SkuPriceDetails is not null, SkuPriceDetails MUST adhere to the following requirements:
  * SkuPriceDetails MUST be associated with a given SkuPriceId.
  * SkuPriceDetails MUST include the FOCUS-defined SKU Price property when an equivalent property is included as a custom property.
  * SkuPriceDetails MUST NOT include properties that are not applicable to the corresponding SkuPriceId.
  * SkuPriceDetails MUST NOT include TokenCacheAction when the *SKU Price* does not meter [*tokens*](#glossary:token) consumed from a request (e.g., tokens generated in a response, or a charge for retaining cached content metered in token-hours).
  * SkuPriceDetails MUST NOT include TokenCacheAction when the *SKU Price* meters request tokens served from or placed into a [*prompt cache*](#glossary:prompt-cache) together with request tokens that were not (e.g., request tokens billed on one meter whether or not they were placed into a *prompt cache*).
  * SkuPriceDetails MUST NOT include TokenDirection when the *SKU Price* does not meter *tokens* (e.g., a charge for retaining cached content metered in token-hours).
  * SkuPriceDetails MUST NOT include TokenDirection when the *SKU Price* meters both tokens consumed from a request and tokens generated in a response.
  * SkuPriceDetails MUST NOT include ProcessingTier when the *SKU Price* does not depend on the processing tier (e.g., an AI model priced at a single processing tier).
  * SkuPriceDetails SHOULD include all FOCUS-defined SKU Price properties listed below that are applicable to the corresponding SkuPriceId.
  * SkuPriceDetails SHOULD include TokenCacheAction when the *SKU Price* meters only tokens consumed from a request, except when the *SKU Price* meters request tokens served from or placed into a *prompt cache* together with request tokens that were not.
  * SkuPriceDetails SHOULD include TokenDirection when the *SKU Price* meters only input or only output tokens.
  * SkuPriceDetails SHOULD include ProcessingTier when the *SKU Price* depends on the processing tier.
  * SkuPriceDetails SHOULD include all custom SKU Price properties that are applicable to the corresponding SkuPriceId when there is no equivalent FOCUS-defined property.
  * SkuPriceDetails MAY include properties that are already captured in other dedicated columns.
  * SkuPriceDetails properties for a given [ServiceProviderName](#datamodel.costandusage.serviceprovidername) and SkuPriceId MUST adhere to the following requirements:
    * Existing SkuPriceDetails properties SHOULD remain consistent over time.
    * Existing SkuPriceDetails properties SHOULD NOT be removed.
    * Additional SkuPriceDetails properties MAY be added over time.
  * Property key SHOULD remain consistent across comparable *SKUs* having that property, and the values for this key SHOULD remain in a consistent format.
  * Property key MUST begin with the string "x_" unless it is a FOCUS-defined property.
  * Property value MUST represent the value for a single [PricingUnit](#datamodel.costandusage.pricingunit) when the property holds a numeric value.
* FOCUS-defined SKU Price properties MUST adhere to the following requirements:
  * Property key MUST match the spelling and casing specified for the FOCUS-defined property.
  * Property value MUST be of the type specified for that property.
  * Property value MUST represent the value for a single PricingUnit, denominated in the unit of measure specified for that property when the property holds a numeric value.
  * Property value MUST be one of the allowed values specified for that property when allowed values are specified.
* When included, TokenCacheAction MUST adhere to the following requirements:
  * TokenCacheAction MUST be "Read" when the *SKU Price* meters only tokens served from a *prompt cache*.
  * TokenCacheAction MUST be "Write" when the *SKU Price* meters only tokens placed into a *prompt cache* (e.g., a charge a service provider meters as cache creation).
  * TokenCacheAction MUST be "Uncached" when the *SKU Price* meters only request tokens neither served from nor placed into a *prompt cache* (e.g., input tokens that a service provider meters separately from its cache reads and cache writes).
  * TokenCacheAction MUST be "Other" when the *SKU Price* meters a cache-related token charge to which none of the other allowed values apply.
* When included, TokenDirection MUST adhere to the following requirements:
  * TokenDirection MUST be "Input" when the *SKU Price* meters tokens consumed from a request.
  * TokenDirection MUST be "Output" when the *SKU Price* meters tokens generated in a response.
* When included, ProcessingTier MUST adhere to the following requirements:
  * ProcessingTier MUST be "Standard" when the *SKU Price* applies to the default synchronous processing offered by the service provider.
  * ProcessingTier MUST be "Priority" when the *SKU Price* applies to synchronous processing that is served ahead of "Standard" processing.
  * ProcessingTier MUST be "Flex" when the *SKU Price* applies to synchronous processing that is served after "Standard" processing.
  * ProcessingTier MUST be "Batch" when the *SKU Price* applies to asynchronous processing of work submitted as a job and completed within a stated window (e.g., 24 hours).
  * ProcessingTier MUST be "Other" when the *SKU Price* applies to a processing tier to which none of the other allowed values apply.

## FOCUS-Defined Properties

The following keys should be used when applicable to facilitate cross-SKU and cross-service-provider queries for the same conceptual property. FOCUS-defined keys will appear in the list below and custom (e.g., service-provider-defined) keys will be prefixed with "x_" to make them easy to identify as well as prevent collisions.

| Key                      | Description                                                              | Data Type        | Unit of Measure (numeric) or values (string)          |
| :----------------------- | :----------------------------------------------------------------------- | :--------------- | :---------------------------------------------------- |
| CoreCount                | Number of physical or virtual CPUs available<sup>1</sup>                 | Numeric          | Measure: Quantity of Cores                            |
| DiskMaxIops              | Storage maximum sustained input/output operations per second<sup>1</sup> | Numeric          | Measure: Input/Output Operations per Second (IOPS)    |
| DiskSpace                | Storage capacity available                                               | Numeric          | Measure: Gibibytes (GiB)                              |
| DiskType                 | Kind of disk used                                                        | String           | Examples: "SSD", "HDD", "NVMe"                        |
| GpuCount                 | Number of GPUs available                                                 | Numeric          | Measure: Quantity of GPUs                             |
| InstanceType             | Common name of the instance including size, shape, series, etc.          | String           | Examples: "m5d.2xlarge", "NC24rs_v3", "P50"           |
| InstanceSeries           | Common name for the series and/or generation of the instance             | String           | Examples: "M5", "Dadv5", "N2D"                        |
| MemorySize               | RAM allocated for processing                                             | Numeric          | Measure: Gibibytes (GiB<sup>2</sup>)                  |
| ModelDeveloper           | Name of the entity that created the model                                | String           | Examples: "Solora AI", "ModelMesh"                    |
| ModelFamily              | Grouping of related models as defined by the model developer             | String           | Examples: "Solora Reasoning", "ModelMesh General"     |
| ModelId                  | Identifier for the model as it appears in billing, which may be namespaced by the service provider and is not guaranteed to match across service providers | String           | Examples: "solora-reasoning-pro", "modelmesh-general-7b" |
| ModelVersion             | Version of the model within a given model family, as defined by the model developer | String           | Examples: "3.0", "2.5"                                |
| NetworkMaxIops           | Network maximum sustained input/output operations per second<sup>1</sup> | Numeric          | Measure: Input/Output Operations per Second (IOPS)    |
| NetworkMaxThroughput     | Network maximum sustained throughput for data transfer<sup>1</sup>       | Numeric          | Measure: Megabits per second (Mbps)                   |
| OperatingSystem          | Operating system family<sup>3</sup>                                      | String           | Examples: "Linux", "MacOS", "Windows"                 |
| ProcessingTier           | Processing tier the SKU Price applies to<sup>5</sup>                     | String           | Allowed values: "Standard", "Priority", "Flex", "Batch", "Other" |
| Redundancy               | Level of redundancy offered by the SKU                                   | String           | Examples: "Local", "Zonal", "Global"                  |
| StorageClass             | Class or tier of storage provided                                        | String           | Examples: "Hot", "Archive", "Nearline"                |
| TokenCacheAction         | Interaction of the metered tokens with a cache<sup>4</sup>               | String           | Allowed values: "Uncached", "Read", "Write", "Other"  |
| TokenDirection           | Direction of the metered tokens, into or out of the model<sup>4</sup>    | String           | Allowed values: "Input", "Output"                     |

> **Notes:**
>
> 1. In the case of "burstable" SKUs offering variable levels of performance, the baseline or guaranteed value should be used.
> 2. Memory manufacturers still commonly use "GB" to refer to 2<sup>30</sup> bytes, which is known as GiB in other contexts.
> 3. This is the operating system family of the SKU, if it's included with the SKU or the SKU only supports one type of operating system.
> 4. TokenDirection applies to SKUs that meter tokens in one direction only, and TokenCacheAction to SKUs that meter only tokens consumed from a request. The requirements above state when each property applies and what each value identifies. A SKU that bills request tokens on one meter whether or not they were served from or placed into a cache carries no TokenCacheAction, because "Uncached" would misdescribe the tokens that interacted with the cache, and TokenDirection still identifies its tokens as input. Because null is not one of the allowed values, TokenCacheAction is omitted rather than set to null when the interaction of the metered tokens with a cache is not known. [Consumed Quantity](#datamodel.costandusage.consumedquantity) requirements state that a token counted on a "Read" or "Write" row is not also counted on a row that carries neither value. The model developer defines which cache interactions and which token directions a model distinguishes. Which of those a service provider meters as its own charge, and the meter name it uses, vary across service providers and across model versions, so each property identifies one attribute of the metered tokens independently of how a given service provider names its meters. Reasoning tokens are generated in a response, so a SKU that meters them separately carries TokenDirection "Output". Dimensions that qualify a charge without describing the direction of its tokens or their interaction with a cache, such as token modality, reasoning effort, cache retention duration, and context window size, are not values of these properties. [Examples: AI Prompt Caching](#appendix.examples:aipromptcaching) shows both properties on two service providers that meter cache activity differently.
> 5. ProcessingTier applies to SKUs whose capability a service provider prices at more than one processing tier, where each tier trades processing speed or availability against price (e.g., a batch price at half the standard price for the same AI model). A SKU whose price does not depend on the processing tier carries no ProcessingTier (e.g., a model priced at a single processing tier), and ProcessingTier is omitted rather than set to null when the processing tier is not known. ProcessingTier identifies the tier at which the SKU Price applies, not the tier that was requested: work requested at "Priority" that a service provider bills at its "Standard" price is charged against a "Standard" SKU Price. ProcessingTier does not determine [Pricing Category](#datamodel.costandusage.pricingcategory), which follows its own requirements: a tier priced at a predetermined rate is "Standard" (e.g., a "Flex" tier at a published fixed rate, which is lower priority but not dynamically priced), and a charge at any tier is "Committed" when a [*commitment discount*](#glossary:commitment-discount) applies. Capacity reserved through a commitment (e.g., provisioned throughput) is not a processing tier, and quantity-based pricing tiers are not values of this property. [Examples: AI Processing Tier](#appendix.examples:aiprocessingtier) shows the property on two service providers that offer different sets of tiers.

## Examples

```json
{
    "StorageClass": "Archive",
    "CoreCount": 4,
    "x_PremiumProcessing": true
}
```

## Column ID

SkuPriceDetails

## Display Name

SKU Price Details

## Description

A set of properties of a SKU Price ID which are meaningful and common to all instances of that SKU Price ID.

## Content Constraints

| Constraint                 | Value                                           |
| :------------------------- | :---------------------------------------------- |
| Dataset                    | [Cost and Usage](#datamodel.costandusage)       |
| Operating model conditions | [Includes Unit Pricing](#operatingmodelconditions.includesunitpricing) |
| Column type                | Dimension                                       |
| Feature level              | Conditional                                     |
| Allows nulls               | True                                            |
| Data type                  | JSON                                            |
| Value format               | [Key-Value Format](#attributes.key-valueformat) |

## Version Introduced

1.1
