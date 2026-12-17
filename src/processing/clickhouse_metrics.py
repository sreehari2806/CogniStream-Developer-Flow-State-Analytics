
from src.database.clickhouse_connection import get_clickhouse_client

# Connect to ClickHouse
client = get_clickhouse_client()

# Calculate total events
total_events = client.query(
    "SELECT count() FROM developer_events"
).result_rows[0][0]

# Calculate unique developers
total_developers = client.query(
    "SELECT count(DISTINCT developer_id) FROM developer_events"
).result_rows[0][0]

# Count events by source
events_by_source = client.query("""
    SELECT source, count() AS total_events
    FROM developer_events
    GROUP BY source
    ORDER BY source
""")

# Count events by event type
events_by_type = client.query("""
    SELECT event_type, count() AS total_events
    FROM developer_events
    GROUP BY event_type
    ORDER BY event_type
""")

# Display analytics
print("COGNISTREAM - DEVELOPER ACTIVITY ANALYTICS")
print("------------------------------------------")

print("\nTotal Events:", total_events)
print("Total Developers:", total_developers)

print("\nEvents by Source:")
for row in events_by_source.result_rows:
    print(row)

print("\nEvents by Type:")
for row in events_by_type.result_rows:
    print(row)
