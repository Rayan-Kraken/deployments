"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rayan-Kraken/kraken-sample-notebook
Commit : 143968711d5967d716f5066e2eda82c98347343a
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
    tags=['kraken', 'notebook', 'env:dev', 'commit:143968711d5967d716f5066e2eda82c98347343a'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rayan-kraken/kraken-sample-notebook@sha256:32953596deb08aa19915161ad3fad056cbe68809d1bddd5a290806934ff9db20',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
