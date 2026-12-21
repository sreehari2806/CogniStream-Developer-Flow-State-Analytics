import json
from pathlib import Path


def fetch_ide_events():
    """Simulate fetching developer activity from VS Code."""

    mock_response = [
        {
            "id": "ide_001",
            "developer": "developer_01",
            "activity": "coding",
            "file": "main.py",
            "timestamp": "2026-12-21T09:20:00Z",
        },
        {
            "id": "ide_002",
            "developer": "developer_02",
            "activity": "context_switch",
            "file": "analytics.py",
            "timestamp": "2026-12-21T10:00:00Z",
        },
        {
            "id": "ide_003",
            "developer": "developer_01",
            "activity": "coding",
            "file": "data_processor.py",
            "timestamp": "2026-12-21T10:45:00Z",
        },
    ]

    return mock_response


def transform_ide_events(raw_events):
    transformed_events = []

    for event in raw_events:
        transformed_events.append({
            "event_id": event["id"],
            "developer_id": event["developer"],
            "event_timestamp": event["timestamp"],
            "source": "VSCode",
            "event_type": event["activity"],
            "repository": "unknown",
            "event_metadata": json.dumps({
                "file": event["file"],
            }),
        })

    return transformed_events


def save_events(events):
    output_path = Path("data/raw/ide_events.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w") as file:
        json.dump(events, file, indent=4)

    print(f"Saved {len(events)} IDE events to {output_path}")


if __name__ == "__main__":
    raw_events = fetch_ide_events()
    events = transform_ide_events(raw_events)
    save_events(events)

    print("IDE mock extraction completed successfully!")
