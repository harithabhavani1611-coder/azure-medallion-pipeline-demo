"""Medallion (Bronze/Silver/Gold) demo pipeline.

Local, dependency-free version of the pattern Haritha used with
Azure Data Factory + Databricks + PySpark + Delta Lake:
  Bronze = raw data as received
  Silver = cleaned, deduplicated, validated
  Gold   = business-ready aggregates
The PySpark/Delta equivalents are noted in the README.
"""
import csv, json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def bronze():
    rows = list(csv.DictReader(open(ROOT/"data/sales_raw.csv")))
    print(f"Bronze: {len(rows)} raw rows")
    return rows

def silver(rows):
    seen, clean, rejected = set(), [], 0
    for r in rows:
        key = (r["order_id"], r["product"])
        if key in seen or not r["product"].strip():
            rejected += 1; continue
        seen.add(key)
        clean.append({**r, "quantity": int(r["quantity"]),
                      "unit_price": float(r["unit_price"]),
                      "revenue": int(r["quantity"]) * float(r["unit_price"])})
    print(f"Silver: {len(clean)} clean rows, {rejected} duplicate/invalid removed")
    return clean

def gold(rows):
    daily, products = defaultdict(float), defaultdict(float)
    for r in rows:
        daily[r["order_date"]] += r["revenue"]
        products[r["product"]] += r["revenue"]
    out = {"daily_revenue": dict(sorted(daily.items())),
           "top_products": sorted(products.items(), key=lambda x: -x[1])}
    (ROOT/"gold_summary.json").write_text(json.dumps(out, indent=2))
    print("Gold:", json.dumps(out, indent=2))
    return out

if __name__ == "__main__":
    gold(silver(bronze()))
