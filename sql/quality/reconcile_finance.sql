-- Return missing, unexpected or mismatched store/day totals. A clean result is empty.
WITH all_keys AS (
    SELECT trading_date, store_id FROM finance_totals
    UNION
    SELECT trading_date, store_id FROM daily_store_sales
)
SELECT k.trading_date, k.store_id, f.expected_net_cents, m.net_cents AS actual_net_cents
FROM all_keys AS k
LEFT JOIN finance_totals AS f USING (trading_date, store_id)
LEFT JOIN daily_store_sales AS m USING (trading_date, store_id)
WHERE f.store_id IS NULL OR m.store_id IS NULL OR m.net_cents <> f.expected_net_cents
ORDER BY k.trading_date, k.store_id;
