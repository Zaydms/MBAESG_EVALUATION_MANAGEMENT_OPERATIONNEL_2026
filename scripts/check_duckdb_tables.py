from pathlib import Path
import duckdb

ROOT_DIR = Path(__file__).resolve().parents[1]
DB_PATH = ROOT_DIR / "database" / "airbnb.duckdb"


def main():
    if not DB_PATH.exists():
        raise FileNotFoundError(f"DuckDB database not found: {DB_PATH}")

    con = duckdb.connect(str(DB_PATH))

    expected_tables = [
        "raw_hosts",
        "raw_reviews",
        "raw_listings",
        "raw_full_moon_dates",
    ]

    print("DuckDB tables check")
    print("-------------------")

    for table in expected_tables:
        exists = con.execute(
            """
            SELECT COUNT(*)
            FROM information_schema.tables
            WHERE table_name = ?
            """,
            [table],
        ).fetchone()[0]

        if exists == 0:
            print(f"[MISSING] {table}")
            continue

        row_count = con.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        columns = con.execute(f"DESCRIBE {table}").fetchall()

        print(f"[OK] {table}: {row_count} rows")
        print("Columns:")
        for column in columns:
            print(f"  - {column[0]} ({column[1]})")
        print()

    con.close()


if __name__ == "__main__":
    main()