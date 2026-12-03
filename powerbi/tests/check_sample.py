"""Check the committed Power BI CSVs against the repository SQL, or rebuild them with --write."""
import argparse
import csv
import io
import sqlite3
from pathlib import Path

POWERBI = Path(__file__).resolve().parents[1]
SQL = POWERBI.parent / "sql"
DATA = POWERBI / "sample-data"


def read_sql(path):
    return (SQL / path).read_text(encoding="utf-8")


def render(header, rows):
    stream = io.StringIO()
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return stream.getvalue()

def snapshots(db):
    for path in ("schema/create_tables.sql", "seeds/sample_sales.sql",
                 "transformations/daily_sales.sql", "quality/source_checks.sql"):
        db.executescript(read_sql(path))
    assert not db.execute("SELECT * FROM source_violations").fetchall()
    assert not db.execute(read_sql("quality/reconcile_finance.sql")).fetchall()
    report = db.execute(read_sql("reports/morning_sales.sql"))
    header = [field[0] for field in report.description]
    current = report.fetchall()
    assert [(r[1], r[-1]) for r in current] == [("A", 8000), ("B", -500)]
    assert sum(r[-1] for r in current) == 7500
    # Reuse the accepted amounts on an earlier fictional day for the late-feed drill.
    earlier = [("2026-11-21", *row[1:]) for row in current]
    batches = [
        ("2026-11-20", "", "", "MISSING"),
        ("2026-11-21", "2026-11-21", "2026-11-22 07:38", "COMPLETE"),
        ("2026-11-22", "2026-11-21", "2026-11-22 07:38", "STALE"),
        ("2026-11-23", "2026-11-23", "2026-11-24 07:37", "COMPLETE"),
    ]
    return "daily-sales.csv", header, earlier + current, batches

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="rebuild the two demo CSVs")
    args = parser.parse_args()
    with sqlite3.connect(":memory:") as db:
        filename, header, facts, batches = snapshots(db)
    fact_days = {r[0] for r in facts}
    accepted = {(day, stamp) for day, snap, stamp, state in batches
                if state == "COMPLETE" and snap == day}
    for day, snap, stamp, state in batches:
        if state == "MISSING":
            assert not snap and not stamp and day not in fact_days
        else:
            assert snap in fact_days and (snap, stamp) in accepted
            if state == "STALE":
                assert snap < day and day not in fact_days
    files = {filename: render(header, facts),
             "batches.csv": render(["review_day", "published_day", "published_utc", "state"], batches)}
    for name, expected in files.items():
        path = DATA / name
        if args.write:
            path.write_bytes(expected.encode("utf-8"))
        elif path.read_text(encoding="utf-8") != expected:
            raise SystemExit(f"{name} differs from the SQL fixture. Review the change and rebuild.")
    print(f"PASS | {len(facts)} fact rows | {len(batches)} review days | {', '.join(files)}")


if __name__ == "__main__":
    main()
