"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rayan-Kraken/kraken-sample-notebook
Commit : 3fe49497c63dcc56377e2f14d445572888d65778
"""

from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-notebook-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=['kraken', 'notebook', 'env:prod', 'commit:3fe49497c63dcc56377e2f14d445572888d65778'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rayan-kraken/kraken-sample-notebook@sha256:59e2d06c32c7c9ff31014d5ad5ed5c6b2ffddac410dc08b3cbb6a1081d9805e4',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
