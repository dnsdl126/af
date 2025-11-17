from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator


def print_hello():
    print("Hello from Airflow & WSL!")


with DAG(
    dag_id="test_hello_dag",
    description="WSL + Airflow 첫 연습 DAG",
    start_date=datetime(2025, 1, 1),
    schedule_interval=None,
    catchup=False,
    tags=["practice"],
) as dag:
    hello_task = PythonOperator(
        task_id="hello_task",
        python_callable=print_hello,
    )
