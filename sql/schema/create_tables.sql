-- Posted amounts are positive integer cents in one currency.
CREATE TABLE stores (
    store_id TEXT PRIMARY KEY NOT NULL,
    display_name TEXT NOT NULL
);

-- Repeated deliveries are intentional. Validate conflicting versions before reporting.
CREATE TABLE pos_events (
    event_id TEXT NOT NULL,
    version INTEGER NOT NULL CHECK (version >= 1),
    trading_date TEXT NOT NULL,
    store_id TEXT NOT NULL,
    kind TEXT NOT NULL CHECK (kind IN ('sale', 'refund')),
    amount_cents INTEGER NOT NULL CHECK (amount_cents >= 0)
);

CREATE TABLE finance_totals (
    trading_date TEXT NOT NULL,
    store_id TEXT NOT NULL,
    expected_net_cents INTEGER NOT NULL,
    PRIMARY KEY (trading_date, store_id)
);
