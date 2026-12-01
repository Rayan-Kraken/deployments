"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rxyan1/kraken-bootstrap
Commit : 59d50d821e32ae2b1d5c6561064ec1237c700690
"""

from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap-dev',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=['kraken', 'python', 'env:dev', 'commit:59d50d821e32ae2b1d5c6561064ec1237c700690'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rxyan1/kraken-bootstrap@sha256:34f0f8470e277fedfac15a4e897ce1bacd0ece880e95a1d4aacae218977abf21',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
