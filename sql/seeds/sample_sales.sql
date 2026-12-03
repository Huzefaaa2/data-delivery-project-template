INSERT INTO stores (store_id, display_name) VALUES
    ('A', 'North store'),
    ('B', 'South store');

INSERT INTO pos_events (event_id, version, trading_date, store_id, kind, amount_cents) VALUES
    ('S1', 1, '2026-11-23', 'A', 'sale',   10000),
    ('R1', 1, '2026-11-23', 'A', 'refund',  1500),
    ('R1', 2, '2026-11-23', 'A', 'refund',  2000),
    ('R1', 2, '2026-11-23', 'A', 'refund',  2000), -- same delivery again
    ('R2', 1, '2026-11-23', 'B', 'refund',   500);

-- Fictional, independent control totals supplied by Finance.
INSERT INTO finance_totals (trading_date, store_id, expected_net_cents) VALUES
    ('2026-11-23', 'A', 8000),
    ('2026-11-23', 'B', -500);
