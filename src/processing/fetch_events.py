
from src.database.clickhouse_connection import get_clickhouse_client

# Connect to ClickHouse
client = get_clickhouse_client()

# Retrieve developer activity records
result = client.query("""
    SELECT
        event_id,
        developer_id,
        event_timestamp,
        source,
        event_type
    FROM cognistream.developer_events
    ORDER BY event_timestamp
""")

# Display the records
print("COGNISTREAM - DEVELOPER ACTIVITY DATA")
print("-------------------------------------")

for row in result.result_rows:
    print(row)

print("\nTotal records retrieved:", len(result.result_rows))
