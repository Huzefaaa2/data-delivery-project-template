# Calculate daily net sales

[daily_sales.sql](daily_sales.sql) builds three views. Start with `distinct_pos_events` to see identical redeliveries collapse. Use `current_pos_events` to see the latest version of each event. Query `daily_store_sales` for gross sales, refunds, net sales and event count by store and trading date.

[Run the full example](../README.md)
