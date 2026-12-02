"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rayan-Kraken/kraken-sample-dbt
Commit : 2007d9b58c545fee211a50e84bdcc8d0a2a64167
"""

from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-dbt-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=['kraken', 'dbt', 'env:dev', 'commit:2007d9b58c545fee211a50e84bdcc8d0a2a64167'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rayan-kraken/kraken-sample-dbt@sha256:a6b7dd5192b8eaaa877aa5e79db2dbc42cb9549c1415e705e250aeedf82c40fd',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
