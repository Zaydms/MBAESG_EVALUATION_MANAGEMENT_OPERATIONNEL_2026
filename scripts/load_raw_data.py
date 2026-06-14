from pathlib import Path
import duckdb

ROOT_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = ROOT_DIR / "data" / "raw"
DB_PATH = ROOT_DIR / "database" / "airbnb.duckdb"

HOSTS_PATH = RAW_DIR / "hosts.csv"
REVIEWS_PATH = RAW_DIR / "reviews.csv"
LISTINGS_PATH = RAW_DIR / "listings.csv"
FULL_MOON_PATH = RAW_DIR / "seed_full_moon_dates.csv"


def check_file(path: Path) -> None:
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")


def main():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    for path in [HOSTS_PATH, REVIEWS_PATH, LISTINGS_PATH, FULL_MOON_PATH]:
        check_file(path)

    con = duckdb.connect(str(DB_PATH))

    con.execute(f"""
        CREATE OR REPLACE TABLE raw_hosts AS
        SELECT *
        FROM read_csv_auto('{HOSTS_PATH.as_posix()}', header=true);
    """)

    con.execute(f"""
        CREATE OR REPLACE TABLE raw_reviews AS
        SELECT *
        FROM read_csv_auto('{REVIEWS_PATH.as_posix()}', header=true);
    """)

    con.execute(f"""
        CREATE OR REPLACE TABLE raw_listings AS
        SELECT *
        FROM read_csv_auto('{LISTINGS_PATH.as_posix()}', header=true);
    """)

    con.execute(f"""
        CREATE OR REPLACE TABLE raw_full_moon_dates AS
        SELECT *
        FROM read_csv_auto('{FULL_MOON_PATH.as_posix()}', header=true);
    """)

    tables = con.execute("SHOW TABLES").fetchall()

    print("Raw data loaded successfully into DuckDB.")
    print(f"Database path: {DB_PATH}")
    print("Tables created:")

    for table in tables:
        table_name = table[0]
        count = con.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
        print(f"- {table_name}: {count} rows")

    con.close()


if __name__ == "__main__":
    main()