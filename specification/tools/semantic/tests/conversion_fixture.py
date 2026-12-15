"""The test registry that the cases in conversion-rules.md run against.

The entities are named after real FOCUS entities, but they are fixed here so the
cases do not change when the specification does. conversion-rules.md lists them.
"""

CU = "datasets/cost_and_usage"
BP = "datasets/billing_period"


def col(ident, display, dataset="CostAndUsage", folder=CU):
    return {"type": "col", "id": ident, "display": display, "dataset": dataset, "aliases": [],
            "anchor": f"datamodel.{dataset.lower()}.{ident.lower()}",
            "source": f"{folder}/columns/{ident.lower()}.md"}


def val(column, value, dataset="CostAndUsage", folder=CU):
    return {"type": "val", "id": f"{column}.{value}", "column": column, "value": value,
            "dataset": dataset, "display": f'"{value}"', "aliases": [],
            "anchor": f"datamodel.{dataset.lower()}.{column.lower()}",
            "source": f"{folder}/columns/{column.lower()}.md"}


def ds(ident, display, folder):
    return {"type": "ds", "id": ident, "display": display, "aliases": [],
            "anchor": f"datamodel.{ident.lower()}", "source": f"{folder}/dataset.md"}


def other(kind, ident, display, anchor, source, **extra):
    return {"type": kind, "id": ident, "display": display, "aliases": [], "anchor": anchor,
            "source": source, **extra}


def term(key, display):
    return other("term", key, display, f"glossary:{key}", f"glossary.md#glossary:{key}")


ENTRIES = [
    ds("CostAndUsage", "Cost and Usage", CU),
    ds("InvoiceDetail", "Invoice Detail", "datasets/invoice_detail"),
    ds("BillingPeriod", "Billing Period", BP),
    col("BilledCost", "Billed Cost"),
    col("BilledCost", "Billed Cost", "InvoiceDetail", "datasets/invoice_detail"),
    col("ChargeCategory", "Charge Category"),
    col("ChargeClass", "Charge Class"),
    col("ContractApplied", "Contract Applied"),
    col("Tags", "Tags"),
    col("BillingPeriodStatus", "Billing Period Status", "BillingPeriod", BP),
    val("ChargeCategory", "Usage"),
    val("ChargeCategory", "Tax"),
    val("ChargeClass", "Correction"),
    val("BillingPeriodStatus", "Open", "BillingPeriod", BP),
    other("attr", "DateTimeFormat", "Date/Time Format", "attributes.date/timeformat",
          "attributes/date_time_format.md"),
    other("omc", "IncludesRegions", "Includes Regions", "omc.includesregions",
          "operating_model_conditions/includesregions.md"),
    other("obj", "ContractAppliedObject", "Contract Applied Object",
          "datamodel.costandusage.contractapplied.contractappliedobject", f"{CU}/columns/contractapplied.md"),
    other("schema", "ContractAppliedObjectSchema", "Contract Applied Object Schema",
          "schemas.contractappliedobjectschema", "schemas/contract_applied_object_schema.md"),
    other("meta", "DataGenerator", "Data Generator", "metadata.datagenerator", "metadata/data_generator.md"),
    other("meta", "Schema", "Schema", "metadata.schema", "metadata/schema/schema.md"),
    term("charge", "Charge"),
    term("billing-period", "Billing Period"),
    term("commitment-discount", "Commitment Discount"),
]
