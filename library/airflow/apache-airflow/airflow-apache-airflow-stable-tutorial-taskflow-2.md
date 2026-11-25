---
title: "Pythonic Dags with the TaskFlow API: Step 2: Write Your Tasks with @task"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Pythonic Dags with the TaskFlow API: Step 2: Write Your Tasks with @task."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow-3.md
---

# Pythonic Dags with the TaskFlow API

> Source: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pythonic Dags with the TaskFlow API: Step 2: Write Your Tasks with @task.

## Step 2: Write Your Tasks with @task

With TaskFlow, each task is just a regular Python function. You can use the @task decorator to turn it into a task that Airflow can schedule and run. Here’s the extract task:

airflow/example_dags/tutorial_taskflow_api.py

```
@task()
def extract():
    """
    #### Extract task
    A simple Extract task to get data ready for the rest of the data
    pipeline. In this case, getting data is simulated by reading from a
    hardcoded JSON string.
    """
    data_string = '{"1001": 301.27, "1002": 433.21, "1003": 502.22}'

    order_data_dict = json.loads(data_string)
    return order_data_dict

```

The function’s return value is passed to the downstream task — no manual use of XComs required. Under the hood, TaskFlow uses XComs to manage data passing automatically, abstracting away the complexity of manual XCom management from the previous methods. You’ll define transform and load tasks using the same pattern.

Notice the use of @task(multiple_outputs=True) above — this tells Airflow that the function returns a dictionary of values that should be split into individual XComs. Each key in the returned dictionary becomes its own XCom entry, which makes it easy to reference specific values in downstream tasks. If you omit multiple_outputs=True, the entire dictionary is stored as a single XCom instead, and must be accessed as a whole.

## Step 3: Build the Flow

Once the tasks are defined, you can build the pipeline by simply calling them like Python functions. Airflow uses this functional invocation to set task dependencies and manage data passing.

airflow/example_dags/tutorial_taskflow_api.py

```
order_data = extract()
order_summary = transform(order_data)
load(order_summary["total_order_value"])

```

That’s it! Airflow knows how to schedule and orchestrate your pipeline from this code alone.

## Running Your Dag

To enable and trigger your Dag:
1. Navigate to the Airflow UI.
1. Find your Dag in the list and click the toggle to enable it.
1. You can trigger it manually by clicking the “Trigger Dag” button, or wait for it to run on its schedule.

## What’s Happening Behind the Scenes?

If you’ve used Airflow 1.x, this probably feels like magic. Let’s compare what’s happening under the hood.

## The “Old Way”: Manual Wiring and XComs

Before the TaskFlow API, you had to use Operators like PythonOperator and pass data manually between tasks using XComs.

Here’s what the same Dag might have looked like using the traditional approach:

```
import json
import pendulum
from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator

def extract():
    # Old way: simulate extracting data from a JSON string
    data_string = '{"1001": 301.27, "1002": 433.21, "1003": 502.22}'
    return json.loads(data_string)

def transform(ti):
    # Old way: manually pull from XCom
    order_data_dict = ti.xcom_pull(task_ids="extract")
    total_order_value = sum(order_data_dict.values())
    return {"total_order_value": total_order_value}

def load(ti):
    # Old way: manually pull from XCom
    total = ti.xcom_pull(task_ids="transform")["total_order_value"]
    print(f"Total order value is: {total:.2f}")

with DAG(
    dag_id="legacy_etl_pipeline",
    schedule=None,
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    tags=["example"],
) as dag:
    extract_task = PythonOperator(task_id="extract", python_callable=extract)
    transform_task = PythonOperator(task_id="transform", python_callable=transform)
    load_task = PythonOperator(task_id="load", python_callable=load)

    extract_task >> transform_task >> load_task

```

Note

This version produces the same result as the TaskFlow API example, but requires explicit management of XComs and task dependencies.

## The TaskFlow Way

Using TaskFlow, all of this is handled automatically.

airflow/example_dags/tutorial_taskflow_api.py
