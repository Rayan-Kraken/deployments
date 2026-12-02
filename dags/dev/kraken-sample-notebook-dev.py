"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rayan-Kraken/kraken-sample-notebook
Commit : 264a1fa050e5c2528c32e62f19aea0f575929c7c
"""

from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-notebook-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=['kraken', 'notebook', 'env:dev', 'commit:264a1fa050e5c2528c32e62f19aea0f575929c7c'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rayan-kraken/kraken-sample-notebook@sha256:b1c1147162ef42d2454d9a0c4b3a5b35b0aa06fc0013d1be41ebc3976669b153',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
