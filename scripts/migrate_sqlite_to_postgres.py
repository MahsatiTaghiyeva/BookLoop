import argparse
import os
from pathlib import Path

from sqlalchemy import MetaData, create_engine, select, text
from sqlalchemy.engine import URL


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "instance" / "bookloop.db"

TABLES = [
    "categories",
    "users",
    "books",
    "listings",
    "listing_images",
    "favorites",
    "exchange_requests",
    "purchase_requests",
    "messages",
    "notifications",
    "reports",
    "reviews",
]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Actually migrate data to PostgreSQL",
    )
    args = parser.parse_args()

    if not SOURCE.is_file():
        raise RuntimeError(f"SQLite database not found: {SOURCE}")

    source_engine = create_engine(
        URL.create(
            "sqlite",
            database=f"file:{SOURCE}",
            query={"mode": "ro", "uri": "true"},
        )
    )

    source_metadata = MetaData()
    source_metadata.reflect(bind=source_engine)

    data = {}

    with source_engine.connect() as source:
        print("\n===== SOURCE DATABASE =====")

        for name in TABLES:
            table = source_metadata.tables[name]
            rows = [
                dict(row._mapping)
                for row in source.execute(select(table))
            ]
            data[name] = rows
            print(f"{name}: {len(rows)} records")

    source_engine.dispose()

    if not args.apply:
        print("\nDRY RUN COMPLETE")
        print("No database was modified.")
        return

    database_url = os.environ.get("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL is not configured.")

    if database_url.startswith("postgres://"):
        database_url = database_url.replace(
            "postgres://", "postgresql+psycopg://", 1
        )
    elif database_url.startswith("postgresql://"):
        database_url = database_url.replace(
            "postgresql://", "postgresql+psycopg://", 1
        )

    target_engine = create_engine(database_url)

    if target_engine.dialect.name != "postgresql":
        raise RuntimeError("Target must be PostgreSQL.")

    target_metadata = MetaData()
    target_metadata.reflect(bind=target_engine)

    with target_engine.begin() as target:
        # Stop if any destination table already contains data.
        for name in TABLES:
            table = target_metadata.tables[name]
            existing = target.execute(
                select(table.c.id).limit(1)
            ).first()

            if existing:
                raise RuntimeError(
                    f"Migration stopped: {name} is not empty."
                )

        print("\n===== MIGRATING DATA =====")

        for name in TABLES:
            table = target_metadata.tables[name]
            rows = data[name]

            if rows:
                target.execute(table.insert(), rows)

            print(f"{name}: {len(rows)} migrated")

        # Verify row counts before committing.
        for name in TABLES:
            count = target.execute(
                text(f'SELECT COUNT(*) FROM "{name}"')
            ).scalar_one()

            if count != len(data[name]):
                raise RuntimeError(
                    f"Verification failed for {name}"
                )

        # Advance PostgreSQL sequences past the imported IDs.
        for name in TABLES:
            if not data[name]:
                continue

            sequence = target.execute(
                text("SELECT pg_get_serial_sequence(:table, 'id')"),
                {"table": name},
            ).scalar_one()

            if sequence:
                target.execute(
                    text(
                        f"SELECT setval(CAST(:seq AS regclass), "
                        f'(SELECT MAX(id) FROM "{name}"), true)'
                    ),
                    {"seq": sequence},
                )

    target_engine.dispose()
    print("\nMIGRATION SUCCESSFUL")
    print("All record counts verified.")


if __name__ == "__main__":
    main()