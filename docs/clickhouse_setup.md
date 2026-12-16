# CogniStream – ClickHouse Database Setup

## Overview
ClickHouse was configured as the analytical database for the CogniStream project.

## Environment
- Database: ClickHouse
- Deployment: Docker Desktop
- Container: cognistream-clickhouse
- HTTP Port: 8123
- Native Port: 9000
- Database: cognistream
- Table: developer_events

## Table Structure
The developer_events table contains:
- event_id
- developer_id
- event_timestamp
- source
- event_type
- repository
- event_metadata

## Data Integration
The cleaned developer activity dataset generated using Python and Polars was imported into ClickHouse.

## Validation Results
- Total records imported: 10
- GitHub events: 2
- Slack events: 2
- VSCode events: 6

## SQL Analytics
SQL queries were executed successfully to calculate:
- Total developer activity events
- Events grouped by source
- Events grouped by event type

## Development Status
Day 3: ClickHouse database setup and initial data integration completed.

Note: The current dataset contains synthetic developer activity records for development and testing.
