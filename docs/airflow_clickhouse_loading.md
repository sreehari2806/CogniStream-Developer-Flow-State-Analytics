## Day 6 – Automated ClickHouse Loading with Airflow

- Created a Python loader to load cleaned developer activity events into ClickHouse.
- Implemented duplicate checking using event IDs to prevent repeated inserts.
- Configured ClickHouse connectivity between Airflow containers and the host machine.
- Integrated the loader into the Apache Airflow DAG.
- Extended the pipeline with three sequential tasks:
  1. Validate developer events.
  2. Clean developer events.
  3. Load developer events into ClickHouse.
- Successfully executed the complete DAG, with all three tasks finishing successfully.
- Verified the Airflow worker can connect to ClickHouse.

**Result:** Developer activity data can now be validated, cleaned, and loaded into ClickHouse through an orchestrated Airflow pipeline.