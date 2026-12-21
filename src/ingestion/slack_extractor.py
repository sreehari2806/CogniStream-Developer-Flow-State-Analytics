import json
from pathlib import Path


def fetch_slack_events():
    """Simulate fetching developer activity from Slack."""

    mock_response = [
        {
            "id": "sl_001",
            "user": "developer_01",
            "channel": "engineering",
            "text": "Started working on project alpha",
            "timestamp": "2026-12-21T09:45:00Z",
        },
        {
            "id": "sl_002",
            "user": "developer_02",
            "channel": "engineering",
            "text": "Reviewing the latest pull request",
            "timestamp": "2026-12-21T10:30:00Z",
        },
    ]

    return mock_response


def transform_slack_events(raw_events):
    transformed_events = []

    for event in raw_events:
        transformed_events.append({
            "event_id": event["id"],
            "developer_id": event["user"],
            "event_timestamp": event["timestamp"],
            "source": "Slack",
            "event_type": "notification",
            "repository": "unknown",
            "event_metadata": json.dumps({
                "channel": event["channel"],
                "message": event["text"],
            }),
        })

    return transformed_events


def save_events(events):
    output_path = Path("data/raw/slack_events.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w") as file:
        json.dump(events, file, indent=4)

    print(f"Saved {len(events)} Slack events to {output_path}")


if __name__ == "__main__":
    raw_events = fetch_slack_events()
    events = transform_slack_events(raw_events)
    save_events(events)

    print("Slack mock extraction completed successfully!")
