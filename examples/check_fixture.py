"""Run with Python 3.8+; only SQLite in the Python standard library is used."""
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE stores (store_id TEXT PRIMARY KEY);
INSERT INTO stores VALUES ('A'), ('B');
CREATE TABLE pos (event_id TEXT, version INTEGER, day TEXT, store_id TEXT,
                  kind TEXT, cents INTEGER);
INSERT INTO pos VALUES
 ('S1', 1, '2026-11-23', 'A', 'sale', 10000),
 ('R1', 1, '2026-11-23', 'A', 'refund', 1500),
 ('R1', 2, '2026-11-23', 'A', 'refund', 2000),
 ('R1', 2, '2026-11-23', 'A', 'refund', 2000),
 ('R2', 1, '2026-11-23', 'B', 'refund', 500);
CREATE VIEW latest AS
 SELECT DISTINCT p.* FROM pos p
 JOIN (SELECT event_id, MAX(version) AS version FROM pos GROUP BY event_id) v
 USING (event_id, version);
CREATE VIEW sales_mart AS
 SELECT day, store_id, COUNT(*) AS events,
        SUM(CASE WHEN kind='refund' THEN -cents ELSE cents END) AS net_cents
 FROM latest GROUP BY day, store_id;
""")

def snapshot():
    conflicts = db.execute("""
        SELECT event_id, version FROM (SELECT DISTINCT * FROM pos)
        GROUP BY event_id, version HAVING COUNT(*) > 1
    """).fetchall()
    if conflicts:
        raise ValueError("Conflicting event version")
    if db.execute("""
        SELECT 1 FROM latest LEFT JOIN stores USING (store_id)
        WHERE stores.store_id IS NULL LIMIT 1
    """).fetchone():
        raise ValueError("Unknown store")
    return db.execute("SELECT store_id, events, net_cents FROM sales_mart ORDER BY store_id").fetchall()

expected = [('A', 2, 8000), ('B', 1, -500)]
assert snapshot() == expected
db.execute("INSERT INTO pos SELECT * FROM pos")
assert snapshot() == expected
for row, message in [
    (('S1', 1, '2026-11-23', 'A', 'sale', 9999), "Conflicting event version"),
    (('S2', 1, '2026-11-23', 'UNKNOWN', 'sale', 100), "Unknown store"),
]:
    db.execute("SAVEPOINT bad_input")
    db.execute("INSERT INTO pos VALUES (?, ?, ?, ?, ?, ?)", row)
    try:
        snapshot()
    except ValueError as exc:
        assert str(exc) == message
    else:
        raise AssertionError("Invalid input passed")
    finally:
        db.execute("ROLLBACK TO bad_input")
        db.execute("RELEASE bad_input")
print("PASS: A = 80.00 (2 events), B = -5.00. Replay, conflict and unknown-key checks passed.")
