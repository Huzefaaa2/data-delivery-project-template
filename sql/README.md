# Daily net sales in SQL

Trace a posted sale and a corrected refund from raw events to the store manager’s morning report. All sample records are fictional.

## Run the example

From the repository root, run the following command with Python 3.8 or later. It uses the built-in SQLite engine and a new in-memory database on every run.

```sh
python3 examples/check_fixture.py
```

Store A has net sales of 8,000 cents (80.00). Store B has −500 cents (−5.00). The runner checks those totals against Finance, replays the input and injects invalid records to exercise the quality checks.

## Explore the SQL

| Folder | What to look for |
| --- | --- |
| [schema/](schema/README.md) | Create the event, store and Finance tables. |
| [seeds/](seeds/README.md) | Load a correction and an identical redelivery. |
| [transformations/](transformations/README.md) | Keep one current event and aggregate by store and date. |
| [quality/](quality/README.md) | Catch source errors and reconcile report totals to Finance. |
| [reports/](reports/README.md) | Read the morning store report. |

To explore in a SQLite editor, open an empty database. Run the schema, seed, transformation and source-check scripts in that order, in the same connection. Run `SELECT * FROM source_violations;` and resolve any returned rows before running the report queries. Run the Finance reconciliation against the same dataset.

[Solution design](../docs/daily-sales-design.md) · [Build story #9](https://github.com/Huzefaaa2/data-delivery-project-template/issues/9) · [Finance reconciliation task #12](https://github.com/Huzefaaa2/data-delivery-project-template/issues/12)
