"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rayan-Kraken/kraken-sample-notebook
Commit : ffee7a8d8ad211fa2c157791b1e1208e4c42c3ee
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
    tags=['kraken', 'notebook', 'env:dev', 'commit:ffee7a8d8ad211fa2c157791b1e1208e4c42c3ee'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rayan-kraken/kraken-sample-notebook@sha256:cbb5a6d231b71825a2f6d334fbcbed222d44ccd6e2183115d3836c8c5a7d7985',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
