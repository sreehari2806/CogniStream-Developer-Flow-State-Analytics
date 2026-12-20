from datetime import datetime, timezone

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator


with DAG(
    dag_id="cognistream_data_pipeline",
    description="Validate, clean and load developer activity data",
    start_date=datetime(2026, 12, 19, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
    tags=["CogniStream", "Data Processing"],
) as dag:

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

    validate_events >> clean_events >> load_events