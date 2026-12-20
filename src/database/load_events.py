import polars as pl

from src.database.clickhouse_connection import get_clickhouse_client


def load_events():
    """Load new cleaned developer events into ClickHouse."""

    file_path = "data/processed/cleaned_events.csv"

    df = pl.read_csv(file_path, try_parse_dates=True)

    client = get_clickhouse_client()

    existing_ids = client.query(
        "SELECT event_id FROM developer_events"
    ).result_rows

    existing_ids = {row[0] for row in existing_ids}

    new_events = df.filter(
        ~pl.col("event_id").is_in(existing_ids)
    )

    if new_events.is_empty():
        print("No new events to insert.")
        print(f"Skipped {df.height} existing events.")
        return

    columns = [
        "event_id",
        "developer_id",
        "event_timestamp",
        "source",
        "event_type",
        "repository",
        "event_metadata",
    ]

    client.insert(
        "developer_events",
        new_events.select(columns).rows(),
        column_names=columns,
    )

    print(f"Total events in CSV: {df.height}")
    print(f"New events inserted: {new_events.height}")
    print(f"Existing events skipped: {df.height - new_events.height}")


if __name__ == "__main__":
    load_events()
