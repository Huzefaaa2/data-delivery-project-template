# Publish and support Daily Net Sales

The checked-in example runs locally. Use the table below when adapting it to a shared Power BI workspace. Record environment-specific values in your release issue.

| Responsibility | Accountable role | What to record |
| --- | --- | --- |
| Own the report and KPI rules | Sales analyst with Finance | Semantic model name, report name, business approver |
| Load and reconcile the source | Data engineer | Source connection, completeness rule, batch ID, alert recipient |
| Publish and operate | Workspace or service owner | Target workspace, refresh owner, gateway or cloud connection, support channel and prior accepted version |

## Release

1. Run the [acceptance checks](../../powerbi/tests/README.md). Capture the commit, Desktop version, test results and reviewer in [UAT story #14](https://github.com/Huzefaaa2/data-delivery-project-template/issues/14).
2. Publish from Desktop to the team's chosen test workspace. Set **DemoDataFolder** for that environment or adapt the Power Query source to a managed store. A local CSV folder needs an on-premises data gateway for scheduled refresh in the Power BI service. Use a shared path the gateway service account can read.
3. Configure the semantic model connection and refresh schedule. Run an on-demand refresh and read its refresh history. Test as a reader and as an operator. Record the target publication time of **07:45 UTC** and test the project's p95 response target over 20 representative requests.
4. After approval, publish the accepted model and report to the delivery workspace. Record links, the accepted commit and the previous version in the release story. In a live implementation the data pipeline must write real publication records and promote only complete snapshots.

## Recover a failed refresh

Check **Refresh history** first, then the source manifest and gateway or connection health. A semantic model refresh failure leaves the previously imported data visible. A newly imported **STALE** manifest explicitly marks a late upstream feed. A failed Power BI refresh cannot update that marker, so monitor the service refresh history separately.

Hold the failed batch. Tell Sales Operations which day and locations are affected and identify the last accepted UTC timestamp. Restore the previous accepted report/model version if a release introduced the problem. Replay and reconcile the source, refresh the model, repeat the control cases and record recovery in [support task #15](https://github.com/Huzefaaa2/data-delivery-project-template/issues/15).

[Microsoft’s scheduled refresh guidance](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh) · [Expected report behavior](../../powerbi/tests/README.md)
