"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rayan-Kraken/kraken-sample-dbt
Commit : 181332ea93c77b89085098d05ca93c994fcfa62d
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
    tags=['kraken', 'dbt', 'env:dev', 'commit:181332ea93c77b89085098d05ca93c994fcfa62d'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rayan-kraken/kraken-sample-dbt@sha256:acc49b84d6ec0bcebd37dfcede48f71684feaf791ac1136d908cb59bee0deb5e',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
