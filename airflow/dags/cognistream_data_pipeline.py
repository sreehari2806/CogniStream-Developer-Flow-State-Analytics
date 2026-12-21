
from datetime import datetime, timezone

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator


with DAG(
    dag_id="cognistream_data_pipeline",
    description="Complete developer activity ingestion and analytics pipeline",
    start_date=datetime(2026, 12, 19, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    tags=["CogniStream", "Data Processing"],
) as dag:

    github_extraction = BashOperator(
        task_id="extract_github_events",
        bash_command=(
            "cd /opt/airflow/project && "
            "python -m src.ingestion.github_extractor"
        ),
    )

    slack_extraction = BashOperator(
        task_id="extract_slack_events",
        bash_command=(
            "cd /opt/airflow/project && "
            "python -m src.ingestion.slack_extractor"
        ),
    )

    ide_extraction = BashOperator(
        task_id="extract_ide_events",
        bash_command=(
            "cd /opt/airflow/project && "
            "python -m src.ingestion.ide_extractor"
        ),
    )

    combine_ingestion = BashOperator(
        task_id="combine_ingested_events",
        bash_command=(
            "cd /opt/airflow/project && "
            "python -m src.ingestion.combined_ingestion"
        ),
    )

    convert_events = BashOperator(
        task_id="convert_json_to_csv",
        bash_command=(
            "cd /opt/airflow/project && "
            "python -m src.processing.json_to_csv"
        ),
    )

    validate_events = BashOperator(
        task_id="validate_developer_events",
        bash_command=(
            "cd /opt/airflow/project && "
            "python -m src.processing.validate_events"
        ),
    )

    clean_events = BashOperator(
        task_id="clean_developer_events",
        bash_command=(
            "cd /opt/airflow/project && "
            "python -m src.processing.clean_events"
        ),
    )

    load_events = BashOperator(
        task_id="load_developer_events",
        bash_command=(
            "cd /opt/airflow/project && "
            "python -m src.database.load_events"
        ),
    )

    (
        github_extraction
        >> slack_extraction
        >> ide_extraction
        >> combine_ingestion
        >> convert_events
        >> validate_events
        >> clean_events
        >> load_events
    )
