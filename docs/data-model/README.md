# Daily Net Sales model and KPIs

**Sales** holds one row per trading date and store. **Store** has one row per store ID and filters Sales through a one-to-many relationship. Amounts stay in integer cents until the measure formats them. The date selector picks one reporting snapshot at a time.

```mermaid
flowchart TD
  P["Posted sales and refunds"] --> S["SQL daily store sales"]
  S --> F["Sales by date and store"]
  D["Store directory in model"] -->|Store ID| F
  B["Batch publication record"] -->|Published trading day| M["DAX measures"]
  F --> M
```

**Batch** is a disconnected selector. Measures take the latest selected review day, look up its published snapshot and filter the fact table to that date. Clearing the slicer selects the latest review day. A late feed points back to a prior snapshot. A missing batch produces blank amounts or counts.

| Metric | Business definition and filter behavior | Unit | Definition owner |
| --- | --- | --- | --- |
| Gross sales | Sum gross cents for the published trading day and selected stores, divided by 100 | Single-currency amount | Finance |
| Refunds | Sum positive refund cents for the same filters, divided by 100 | Single-currency amount | Finance |
| Net sales | Sum net cents from SQL, divided by 100. A refund-only day is negative | Single-currency amount | Finance |
| Posted events | Count current posted events contributing to the visible store/day rows | Events | Sales Operations |
| Refresh status, snapshot date, last complete load UTC | Read the publication record for the review day. The timestamp belongs to the accepted snapshot, including when a later feed is stale | Status, date and UTC time | Data engineering |

[Editable model](../../powerbi/DailyNetSales.SemanticModel/model.bim) · [Acceptance checks](../../powerbi/tests/README.md) · [Report story](https://github.com/Huzefaaa2/data-delivery-project-template/issues/11)
