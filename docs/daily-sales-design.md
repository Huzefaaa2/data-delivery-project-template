# Daily sales report · Solution record

**Owner** · Data analyst and data engineer. **Reviewers** · Sales Operations, Finance and the service owner. **Status** · Fictional training record.

## Discovery and scope

Sales Operations prepares a store comparison for the 08:00 UTC call. Finance wants to trace each number to posted events. The goal is a median of 10 minutes or less over ten pilot mornings, using 45 minutes as an illustrative baseline. The sponsor decides whether to extend to more stores. Pilot scope covers posted sales and refunds in a single currency for two stores. Margin, taxes, customer data, forecasting and currency conversion are excluded. Ask who owns a restated trading date, how refunds post and how to flag an incomplete feed.

## Solution vision

| Role | Need | Design response |
| --- | --- | --- |
| Manager | Decide which store needs a call | Filter store/day and show latest complete date |
| Finance | Reproduce the number | Keep original events and link refunds to the posting date |
| Analyst | Define one comparable measure | Net = posted gross less positive refund amounts |
| Engineer | Recover from corrected or repeated inputs | Keep versions and recompute affected store/day aggregates |
| Support | Distinguish a quiet store from a late load | Validate batch completeness and serve the previous accepted snapshot with its timestamp on failure |

## Sources, target and ownership

| Dataset | Grain / key | Fields and rules |
| --- | --- | --- |
| POS / Finance operations | event_id × version | event_id TEXT, version INTEGER, trading_date DATE (UTC), store_id TEXT, kind sale/refund, amount_cents INTEGER nonnegative. All required. Retain batch ID and source update timestamp in a deployed system. |
| Store directory / retail operations | store_id | Required unique store_id and display_name. Quarantine an unknown key and hold promotion. |
| Current posted lines / engineer | one event_id | Select highest version. Identical duplicates collapse. A conflicting payload for one ID/version blocks output. |
| Daily mart / analytics | trading_date × store_id | Gross, refund amount, net, count and freshness marker. Changes to store or date require recalculating old and new groups. |

```mermaid
flowchart TD
  P["Versioned POS events"] --> V["Validate and choose current event"]
  S["Store directory"] --> V
  V --> G{"Keys and batch complete?"}
  G -->|Yes| A["Aggregate store and trading date"]
  G -->|No| H["Hold last complete snapshot"]
  A --> F["Finance reconciliation"]
  F --> R["Morning sales report"]
```

## Acceptance and support

A 100.00 sale and a corrected 20.00 refund yield 80.00 from two current events; a refund-only day can be negative. Finance reconciles differences at currency precision. A reader can filter by date/store and see freshness. Target publication is 07:45 UTC and p95 retrieval under 3 seconds over 20 representative requests. Reader access excludes customer fields. The local fixture covers metric and failure rules. Timing, access control, business UAT and production deployment require separate evidence.

If the cutoff is missed, hold promotion, mark the last snapshot stale, record affected dates and owners, replay the retained batch, compare counts and net, then promote. Roll back to the previous accepted snapshot if a release changes published totals without an approved restatement.