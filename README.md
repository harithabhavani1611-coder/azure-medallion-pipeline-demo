# Azure Medallion Pipeline Demo

A small, runnable demo of the medallion architecture pattern by **Haritha Bhavani**,
Azure Data Engineer (Azure Data Factory, Databricks, PySpark, Python, SQL, Delta Lake).

> This is a portfolio demo with sample data — it shows the pattern, it is not production data.

## Architecture
```mermaid
flowchart LR
  A[Source data] --> B[Bronze: raw, as received]
  B --> C[Silver: cleaned, deduplicated, validated]
  C --> D[Gold: daily revenue, top products]
```
In Azure: ADF orchestrates ingestion to ADLS Gen2 (Bronze), Databricks/PySpark
transforms to Delta Lake Silver tables, and Gold aggregates feed reporting.

## What it does
- **Bronze** — reads raw sales rows exactly as received (7 rows, including a duplicate and a missing product).
- **Silver** — removes duplicates and invalid rows, casts types, computes revenue (5 clean rows).
- **Gold** — daily revenue and top products, written to `gold_summary.json`.

## Run it (no installs needed)
```bash
python3 src/pipeline.py
```

## Skills shown
ETL/ELT design, medallion architecture, data-quality checks (deduplication,
null validation), Python, and the ADF/Databricks/PySpark/Delta Lake pattern
this mirrors. A QA background (Amazon) is why validation is a first-class step.

## About
Hyderabad-based, immediate joiner, exploring Azure Data Engineer / entry-level AI Engineer roles.
