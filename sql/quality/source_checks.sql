-- The runner stops before displaying the report if this view contains any rows.
CREATE VIEW source_violations AS
SELECT 'Conflicting event version' AS problem, event_id AS source_key
FROM distinct_pos_events
GROUP BY event_id, version
HAVING COUNT(*) > 1
UNION ALL
SELECT 'Unknown store', e.event_id
FROM current_pos_events AS e
LEFT JOIN stores AS s USING (store_id)
WHERE s.store_id IS NULL;
