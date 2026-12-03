"""Run the SQL walkthrough with Python 3.8+ and the standard library."""
from pathlib import Path
import sqlite3

SQL = Path(__file__).resolve().parents[1] / "sql"


def query(path):
    return (SQL / path).read_text(encoding="utf-8")


def check_sources(db):
    violation = db.execute("SELECT problem FROM source_violations LIMIT 1").fetchone()
    if violation:
        raise ValueError(violation[0])


def show_report(db, path):
    rows = db.execute(query(path))
    print(" | ".join(column[0] for column in rows.description))
    for row in rows:
        print(" | ".join(map(str, row)))


def run(db):
    for path in (
        "schema/create_tables.sql",
        "seeds/sample_sales.sql",
        "transformations/daily_sales.sql",
        "quality/source_checks.sql",
    ):
        db.executescript(query(path))

    report = query("reports/morning_sales.sql")
    reconciliation = query("quality/reconcile_finance.sql")
    expected = [
        ("2026-11-23", "A", "North store", 2, 10000, 2000, 8000),
        ("2026-11-23", "B", "South store", 1, 0, 500, -500),
    ]
    check_sources(db)
    assert db.execute(report).fetchall() == expected
    assert db.execute(reconciliation).fetchall() == []
    show_report(db, "reports/morning_sales.sql")

    # Replay every event. Both the signed totals and the event counts must hold.
    db.execute("INSERT INTO pos_events SELECT * FROM pos_events")
    check_sources(db)
    assert db.execute(report).fetchall() == expected
    assert db.execute(reconciliation).fetchall() == []

    for row, problem in [
        (("S1", 1, "2026-11-23", "A", "sale", 9999), "Conflicting event version"),
        (("S2", 1, "2026-11-23", "UNKNOWN", "sale", 100), "Unknown store"),
    ]:
        db.execute("SAVEPOINT bad_input")
        db.execute("INSERT INTO pos_events VALUES (?, ?, ?, ?, ?, ?)", row)
        assert db.execute("SELECT problem FROM source_violations").fetchall() == [(problem,)]
        db.execute("ROLLBACK TO bad_input")
        db.execute("RELEASE bad_input")

    # Prove that a one-cent discrepancy is visible to the Finance reviewer.
    db.execute("UPDATE finance_totals SET expected_net_cents = 8001 WHERE store_id = 'A'")
    assert db.execute(reconciliation).fetchall() == [("2026-11-23", "A", 8001, 8000)]
    print("PASS: A = 80.00 (2 events), B = -5.00. Replay, conflict and unknown-key checks passed.")


if __name__ == "__main__":
    with sqlite3.connect(":memory:") as connection:
        run(connection)
