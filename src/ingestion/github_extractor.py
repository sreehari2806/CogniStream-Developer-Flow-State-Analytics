import json
from pathlib import Path


def fetch_github_events():
    """Simulate fetching developer activity from the GitHub API."""

    mock_response = [
        {
            "id": "gh_001",
            "type": "PushEvent",
            "actor": {"login": "developer_01"},
            "repo": {"name": "team/project-alpha"},
            "created_at": "2026-12-21T09:30:00Z",
        },
        {
            "id": "gh_002",
            "type": "PullRequestEvent",
            "actor": {"login": "developer_02"},
            "repo": {"name": "team/project-alpha"},
            "created_at": "2026-12-21T10:15:00Z",
        },
        {
            "id": "gh_003",
            "type": "PushEvent",
            "actor": {"login": "developer_01"},
            "repo": {"name": "team/project-beta"},
            "created_at": "2026-12-21T11:00:00Z",
        },
    ]

    return mock_response


def transform_github_events(raw_events):
    """Convert GitHub activity into the CogniStream event schema."""

    transformed_events = []

    for event in raw_events:
        event_type = (
            "commit"
            if event["type"] == "PushEvent"
            else "notification"
        )

        transformed_events.append({
            "event_id": event["id"],
            "developer_id": event["actor"]["login"],
            "event_timestamp": event["created_at"],
            "source": "GitHub",
            "event_type": event_type,
            "repository": event["repo"]["name"],
            "event_metadata": json.dumps({
                "github_event_type": event["type"]
            }),
        })

    return transformed_events


def save_events(events):
    """Save extracted GitHub events as JSON."""

    output_path = Path("data/raw/github_events.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w") as file:
        json.dump(events, file, indent=4)

    print(f"Saved {len(events)} GitHub events to {output_path}")


if __name__ == "__main__":
    raw_events = fetch_github_events()
    events = transform_github_events(raw_events)
    save_events(events)

    print("GitHub mock extraction completed successfully!")
