"""DAG généré par Kraken : ne pas modifier à la main.

Source : https://github.com/Rayan-Kraken/kraken-sample-dbt
Commit : 102d7e14994a0accf3e43c635f1664c86525b364
"""

from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-dbt-prod',
    schedule='0 6 * * *',
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=['kraken', 'dbt', 'env:prod', 'commit:102d7e14994a0accf3e43c635f1664c86525b364'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/rayan-kraken/kraken-sample-dbt@sha256:00a174de0a1859d7c3e83f53747fc4f841fd944a2a057872cb563407a22a6b13',
        environment={},
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )
