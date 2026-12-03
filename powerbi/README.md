# Daily Net Sales in Power BI
Choose a trading day to compare gross sales, refunds and net sales by store. A refund-only store can finish below zero.

[Open the project board](https://github.com/users/Huzefaaa2/projects/3) · [Report story #11](https://github.com/Huzefaaa2/data-delivery-project-template/issues/11) · [Sales solution record](../docs/daily-sales-design.md) · [Worked KPI record in the Wiki](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki/09%E2%80%90Power%E2%80%90BI%E2%80%90report%E2%80%90handover#daily-net-sales) · [Acceptance checks](tests/README.md)

![Illustrated preview for the normal sample day](../docs/report-design/preview.svg)

## Open the example

1. Clone or download and extract the whole repository. Keep the `.pbip`, `.Report`, and `.SemanticModel` items together inside `powerbi/`.
2. On Windows, open [**DailyNetSales.pbip**](DailyNetSales.pbip) from the local folder in Power BI Desktop. If your Desktop build lists **Power BI Project (.pbip)** or **Enhanced report format (PBIR)** under **File → Options and settings → Options → Preview features**, enable them and restart Desktop.
3. Select **Home → Transform data → Edit parameters**. Set **DemoDataFolder** to the full path to your local [sample-data](sample-data/README.md) folder, for example `C:\Training\data-delivery-project-template\powerbi\sample-data`. Choose **OK**, apply any pending changes and select **Home → Refresh**. The sample uses local CSVs and requires no database credentials.
4. Select **2026-11-23** in **Review day**. Check that net sales are 75.00 across both stores. Select South store and confirm −5.00. Use the [test cases](tests/README.md) to try a late feed and a missing batch.
5. Before committing edits, reset **DemoDataFolder** to blank so a personal file path stays local. Keep the report definition and model changes together.

## Find your work

| If you want to… | Open |
| --- | --- |
| Change a visual, slicer or title | [Report definition](DailyNetSales.Report/definition) or the report canvas in Desktop |
| Edit DAX, Power Query, columns or relationships | [Semantic model](DailyNetSales.SemanticModel/model.bim) or Model view in Desktop |
| Understand the grain and KPI rules | [Model diagram and KPI dictionary](../docs/data-model/README.md) |
| Review the brief and page layout | [Report design](../docs/report-design/README.md) |
| Reconcile the report or capture UAT | [Acceptance checks and DAX queries](tests/README.md) |
| Publish, check freshness or recover a failed refresh | [Operations guide](../docs/operations/README.md) |

The publication timestamps are fixed training inputs. They describe the selected sample day, so the same exercise works whenever you run it. A Desktop refresh simply imports those records again.

[Microsoft’s Power BI Desktop project guide](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview)
