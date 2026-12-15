# CogniStream Event Data Schema

## Overview

CogniStream uses a common event structure to represent
developer activities collected from different sources.

## Data Sources

1. GitHub - Repository and commit activities.
2. Slack - Notification and message event metadata.
3. VS Code - Coding and IDE session activities.

## Common Event Fields

| Field | Description |
|---|---|
| event_id | Unique event identifier |
| developer_id | Anonymous developer identifier |
| event_timestamp | Timestamp of the activity |
| source | Origin of the event |
| event_type | Type of activity |
| repository | Associated repository, if applicable |
| event_metadata | Additional event information |

## Example Event Types

- coding
- coding_session_started
- coding_session_ended
- commit
- notification
- context_switch

## Data Privacy

The initial dataset will use synthetic developer
identifiers and mock activity records.

Private messages, credentials and personal information
will not be included.

## Development Status

Day 2: Common event schema design.
