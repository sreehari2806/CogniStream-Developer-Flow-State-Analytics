import json
from pathlib import Path


def combine_events():
    """Combine GitHub, Slack and IDE events."""

    input_files = [
        Path("data/raw/github_events.json"),
        Path("data/raw/slack_events.json"),
        Path("data/raw/ide_events.json"),
    ]

    all_events = []

    for file_path in input_files:
        with file_path.open("r") as file:
            events = json.load(file)

        all_events.extend(events)
        print(f"Loaded {len(events)} events from {file_path.name}")

    output_path = Path("data/raw/combined_events.json")

    with output_path.open("w") as file:
        json.dump(all_events, file, indent=4)

    print(f"\nTotal combined events: {len(all_events)}")
    print(f"Combined data saved to {output_path}")


if __name__ == "__main__":
    combine_events()
