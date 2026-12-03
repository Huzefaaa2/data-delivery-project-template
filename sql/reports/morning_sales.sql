-- One row per trading date and store with a posted event. Amounts are integer cents.
SELECT m.trading_date, m.store_id, s.display_name, m.event_count,
       m.gross_cents, m.refund_cents, m.net_cents
FROM daily_store_sales AS m
JOIN stores AS s USING (store_id)
ORDER BY m.trading_date, m.store_id;
