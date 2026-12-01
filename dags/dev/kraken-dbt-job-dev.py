"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rxyan1/kraken-dbt-job
Commit : be89b04176b5494fbbd2fd976b363bbe341a8845
"""

from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-dbt-job-dev',
    schedule='15 6 * * *',
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=['kraken', 'dbt', 'env:dev', 'commit:be89b04176b5494fbbd2fd976b363bbe341a8845'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rxyan1/kraken-dbt-job@sha256:5f28a217683eba7f7bb90a12db3411ff61272ba2eaf2d5abecfd535ff3e31e3f',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
