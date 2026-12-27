
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from src.database.clickhouse_connection import get_clickhouse_client

app = FastAPI(
    title="CogniStream API",
    description="Developer Flow-State and Cognitive Load Analytics API",
    version="1.0.0"
)

# Allow requests from the React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CogniStream API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "CogniStream API"
    }


@app.get("/api/metrics/summary")
def get_summary():
    client = None

    try:
        client = get_clickhouse_client()

        total_events = client.query(
            "SELECT count() FROM developer_events"
        ).result_rows[0][0]

        total_developers = client.query(
            "SELECT count(DISTINCT developer_id) FROM developer_events"
        ).result_rows[0][0]

        total_commits = client.query(
            "SELECT count() FROM developer_events WHERE event_type = 'commit'"
        ).result_rows[0][0]

        session_result = client.query("""
            SELECT
                count(),
                sum(JSONExtractInt(event_metadata, 'duration_minutes'))
            FROM developer_events
            WHERE event_type = 'coding_session_ended'
        """).result_rows[0]

        completed_sessions = session_result[0]
        total_coding_minutes = session_result[1] or 0
        total_coding_hours = round(total_coding_minutes / 60, 2)

        return {
            "total_events": total_events,
            "total_developers": total_developers,
            "total_commits": total_commits,
            "completed_sessions": completed_sessions,
            "total_coding_minutes": total_coding_minutes,
            "total_coding_hours": total_coding_hours
        }

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Database query failed: {str(exc)}"
        )

    finally:
        if client:
            client.close()

@app.get("/api/metrics/events-by-source")
def get_events_by_source():
    client = None
    try:
        client = get_clickhouse_client()

        result = client.query("""
            SELECT source, count() AS total_events
            FROM developer_events
            GROUP BY source
            ORDER BY source
        """)

        return {
            "events_by_source": [
                {"source": row[0], "total_events": row[1]}
                for row in result.result_rows
            ]
        }

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Database query failed: {str(exc)}"
        )
    finally:
        if client:
            client.close()


@app.get("/api/metrics/events-by-type")
def get_events_by_type():
    client = None
    try:
        client = get_clickhouse_client()

        result = client.query("""
            SELECT event_type, count() AS total_events
            FROM developer_events
            GROUP BY event_type
            ORDER BY event_type
        """)

        return {
            "events_by_type": [
                {"event_type": row[0], "total_events": row[1]}
                for row in result.result_rows
            ]
        }

    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"Database query failed: {str(exc)}"
        )
    finally:
        if client:
            client.close()
