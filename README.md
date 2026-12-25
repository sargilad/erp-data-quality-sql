# erp-data-quality-sql

SQL data-quality checks for ERP-style data, modeled on a Priority implementation workflow.
The SQL queries are written by hand; Python and pytest run them and verify the results.

## The data

A small video-library database in SQLite, structured like an ERP system:

| Video library | ERP / Priority equivalent |
| --- | --- |
| `store` | Branches / warehouses |
| `customer` | Customers |
| `film`, `category` | Items, item families |
| `inventory` | Stock per warehouse |
| `rental` | Sales orders |
| `payment` | Receipts / payments |

The full schema and data are in `data/video_library.sql`. Each test builds a fresh in-memory copy from it.

## Layout

```
queries/             one .sql file per exercise (the hand-written part)
tests/               one pytest check per query, plus database sanity checks
data/                schema + data script
db.py                loads the data and runs query files
```

## Run

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

A query's test is skipped until its `.sql` file contains a query.

## Roadmap

1. Core queries: filters, joins, aggregation (`GROUP BY`, `HAVING`)
2. Data-quality checks: orphans, duplicates, missing values, inconsistent totals
3. CRUD inside transactions (`INSERT`, `UPDATE`, `DELETE`, rollback)
4. Migration exercise: move the data into a Priority-style schema and reconcile it
