CREATE VIEW distinct_pos_events AS
SELECT DISTINCT event_id, version, trading_date, store_id, kind, amount_cents
FROM pos_events;

CREATE VIEW current_pos_events AS
WITH latest_versions AS (
    SELECT event_id, MAX(version) AS version
    FROM distinct_pos_events
    GROUP BY event_id
)
SELECT e.*
FROM distinct_pos_events AS e
JOIN latest_versions USING (event_id, version);

CREATE VIEW daily_store_sales AS
WITH daily_amounts AS (
    SELECT trading_date, store_id, COUNT(*) AS event_count,
           SUM(CASE WHEN kind = 'sale' THEN amount_cents ELSE 0 END) AS gross_cents,
           SUM(CASE WHEN kind = 'refund' THEN amount_cents ELSE 0 END) AS refund_cents
    FROM current_pos_events
    GROUP BY trading_date, store_id
)
SELECT trading_date, store_id, event_count, gross_cents, refund_cents,
       gross_cents - refund_cents AS net_cents
FROM daily_amounts;
