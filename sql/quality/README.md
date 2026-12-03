# Check sales data quality

[source_checks.sql](source_checks.sql) defines the `source_violations` view. It flags conflicting records for one event version and posted events with unknown stores. The Python runner checks this view before showing the morning report.

[reconcile_finance.sql](reconcile_finance.sql) compares the mart to an independent Finance extract. A clean result has zero rows. A returned row shows the expected and actual cents for that store and date. A missing side has a null amount.

[Run the full example](../README.md)
