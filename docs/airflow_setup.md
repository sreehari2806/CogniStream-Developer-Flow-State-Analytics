# Apache Airflow Setup and Pipeline Orchestration

## 1. Overview

Apache Airflow is used in CogniStream to automate and orchestrate developer activity data processing workflows.

Instead of manually executing Python scripts, Airflow manages the execution sequence and monitors each processing task.

## 2. Environment Setup

Airflow was configured locally using Docker Compose.

**Tools and technologies:**
- Apache Airflow 3.4.1
- Docker Desktop
- Docker Compose
- Python
- Polars 2.2.0

A custom Airflow Docker image was created to include Polars for data processing.

## 3. Project Integration

The existing project source code and data directories were mounted into the Airflow containers.

This allows Airflow tasks to execute the Python processing scripts already developed in CogniStream.

## 4. DAG Implementation

A Directed Acyclic Graph (DAG) named `cognistream_data_pipeline` was created.

The DAG contains two sequential tasks:

1. **validate_developer_events:** Executes the event validation script to inspect the raw developer activity dataset.
2. **clean_developer_events:** Executes the cleaning script to process, sort, and save the validated events.

The cleaning task runs only after the validation task succeeds.

## 5. Pipeline Execution

The DAG was manually triggered through the Airflow command-line interface.

The execution was monitored using Airflow's DAG run and task status commands.

**Execution results:**

| Component | Status |
|---|---|
| DAG run | Success |
| Event validation task | Success |
| Event cleaning task | Success |

The pipeline successfully executed both tasks.

## 6. Outcome

Apache Airflow is now integrated into the CogniStream project.

The initial automated workflow successfully validates and cleans the synthetic developer activity dataset.

This provides the foundation for expanding the pipeline with additional ingestion, analytics, and ClickHouse integration tasks.