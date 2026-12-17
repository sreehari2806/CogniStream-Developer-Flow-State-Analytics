
from src.database.clickhouse_connection import get_clickhouse_client

try:
    # Connect to ClickHouse
    client = get_clickhouse_client()

    # Test the connection
    result = client.query("SELECT 1")

    print("ClickHouse connection successful!")
    print("Test result:", result.result_rows)

except Exception as e:
    print("ClickHouse connection failed!")
    print("Error:", e)
