"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rxyan1/kraken-notebook-job
Commit : a08e2f5aecd4e87936bd5d0b63165b89c3219b39
"""

from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-notebook-job-dev',
    schedule='30 6 * * *',
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=['kraken', 'notebook', 'env:dev', 'commit:a08e2f5aecd4e87936bd5d0b63165b89c3219b39'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rxyan1/kraken-notebook-job@sha256:56d8eafb678f80405cf72e7e8ef77628d45ecca80b614d0d206a2e8eea307e2a',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
