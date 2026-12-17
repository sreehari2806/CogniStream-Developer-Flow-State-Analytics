
import clickhouse_connect

def get_clickhouse_client():
    """Create and return a ClickHouse database connection."""

    client = clickhouse_connect.get_client(
        host="localhost",
        port=8123,
        username="cognistream",
        password="cognistream123",
        database="cognistream"
    )

    return client
