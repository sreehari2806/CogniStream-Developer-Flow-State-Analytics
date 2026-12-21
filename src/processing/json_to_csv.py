import polars as pl
from pathlib import Path


def convert_json_to_csv():
    input_path = Path("data/raw/combined_events.json")
    output_path = Path("data/raw/ingested_developer_events.csv")

    df = pl.read_json(input_path)

    columns = [
        "event_id",
        "developer_id",
        "event_timestamp",
        "source",
        "event_type",
        "repository",
        "event_metadata",
    ]

    df = df.select(columns)
    df.write_csv(output_path)

    print("JSON to CSV conversion completed!")
    print(f"Total events converted: {df.height}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    convert_json_to_csv()