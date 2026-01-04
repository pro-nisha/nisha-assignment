
# Data Quality Automation Framework (BDD)

This repository demonstrates a **submission-ready automation framework** for **data quality testing**
using **Great Expectations**, **dbt**, and **Behave (BDD)** in Python.

## Tools & Libraries
- Python 3.10+
- Great Expectations
- dbt (SQLite adapter)
- Behave (Cucumber BDD)
- Pandas
- SQLite

## Databases / Tables
1. customers
2. orders

## Test Coverage
- Schema validation
- Null checks
- Uniqueness checks
- Referential integrity
- Value range checks
- Row count validation
- Freshness checks
- dbt model tests
- Data drift (basic)

## How to Run
```bash
pip install -r requirements.txt
behave
```

Reports will be generated under `/reports`.

## Screenshots
Execution screenshots are included under `/screenshots`.
