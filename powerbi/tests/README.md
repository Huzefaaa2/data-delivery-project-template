# Daily Net Sales acceptance checks

## Check the data

From the repository root, run the existing SQL test and the report input check. Both use Python 3 and its standard library.

```sh
python examples/check_fixture.py
python powerbi/tests/check_sample.py
```

The second command rebuilds the expected CSV contents in memory and compares them to the committed files. [Store-by-day SQL](../../sql/reports/morning_sales.sql) · [Finance reconciliation SQL](../../sql/quality/reconcile_finance.sql)

## Check the report

[Open the project and refresh](../README.md). Test each row below and clear location filters between cases. In Desktop’s **DAX query view**, run each block in [acceptance.dax](acceptance.dax) separately to reproduce the result from the semantic model.

| Review day and filter | Expected result | What it verifies |
| --- | --- | --- |
| 2026-11-23, all stores | Gross 100.00, refunds 25.00, net 75.00, three posted events in the table | Both stores reconcile to Finance |
| 2026-11-23, North store (A) | Gross 100.00, refunds 20.00, net 80.00, two events | A corrected refund replaces its earlier version |
| 2026-11-23, South store (B) | Gross 0.00, refunds 5.00, net −5.00, one event | A refund-only day keeps its sign |
| 2026-11-22, all stores | Stale, snapshot 2026-11-21, load 2026-11-22 07:38 UTC, net 75.00 | A late feed retains the last complete day |
| 2026-11-20, all stores | Missing, blank amounts and timestamp, no store rows | Missing data cannot masquerade as zero revenue |

## Record the result

In [reconciliation task #12](https://github.com/Huzefaaa2/data-delivery-project-template/issues/12), record the commit, Desktop version, review day, filters, expected value, actual value, tester, date and pass/fail. Attach the output or a screenshot. Log a discrepancy against the report story and rerun the affected cases. The business reviewer records the release decision in [UAT story #14](https://github.com/Huzefaaa2/data-delivery-project-template/issues/14).

[Data model and definitions](../../docs/data-model/README.md) · [Report story](https://github.com/Huzefaaa2/data-delivery-project-template/issues/11)
