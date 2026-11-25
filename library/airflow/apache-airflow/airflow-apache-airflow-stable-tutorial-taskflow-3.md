---
title: "Pythonic Dags with the TaskFlow API: The TaskFlow Way (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Pythonic Dags with the TaskFlow API: The TaskFlow Way (cont. 1)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow-4.md
---

# Pythonic Dags with the TaskFlow API

> Source: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pythonic Dags with the TaskFlow API: The TaskFlow Way (cont. 1).

## The TaskFlow Way (cont. 1)

```

import json

import pendulum

from airflow.sdk import dag, task
@dag(
    schedule=None,
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    tags=["example"],
)
def tutorial_taskflow_api():
    """
    ### TaskFlow API Tutorial Documentation
    This is a simple data pipeline example which demonstrates the use of
    the TaskFlow API using three simple tasks for Extract, Transform, and Load.
    Documentation that goes along with the Airflow TaskFlow API tutorial is
    located
    [here](https://airflow.apache.org/docs/apache-airflow/stable/tutorial_taskflow_api.html)
    """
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
    @task(multiple_outputs=True)
    def transform(order_data_dict: dict):
        """
        #### Transform task
        A simple Transform task which takes in the collection of order data and
        computes the total order value.
        """
        total_order_value = 0

        for value in order_data_dict.values():
            total_order_value += value

        return {"total_order_value": total_order_value}
    @task()
    def load(total_order_value: float):
        """
        #### Load task
        A simple Load task which takes in the result of the Transform task and
        instead of saving it to end user review, just prints it out.
        """

        print(f"Total order value is: {total_order_value:.2f}")
    order_data = extract()
    order_summary = transform(order_data)
    load(order_summary["total_order_value"])
tutorial_taskflow_api()

```

## The TaskFlow Way (cont. 2)

Airflow still uses XComs and builds a dependency graph — it’s just abstracted away so you can focus on your business logic.

## How XComs Work

TaskFlow return values are stored as XComs automatically. These values can be inspected in the UI under the “XCom” tab. Manual xcom_pull() is still possible for traditional operators.

## Error Handling and Retries

You can easily configure retries for your tasks using decorators. For example, you can set a maximum number of retries directly in the task decorator:

```
@task(retries=3)
def my_task(): ...

```

This helps ensure that transient failures do not lead to task failure.

Each retry runs the function again from the start. If the task works through a long list of items, such as copying files, make it a [resumable task](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/resumable-tasks.html#concepts-resumable-tasks-resumable) that records its progress in the [task state store](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/task-state-store.html) after each item, so a retry picks up where it left off instead of starting over.

## Task Parameterization

You can reuse decorated tasks in multiple Dags and override parameters like task_id or retries.

```
start = add_task.override(task_id="start")(1, 2)

```

You can even import decorated tasks from a shared module.

## What to Explore Next

Nice work! You’ve now written your first pipeline using the TaskFlow API. Curious where to go from here?
- Add a new task to the Dag – maybe a filter or validation step
- Modify return values and pass multiple outputs
- Explore retries and overrides with .override(task_id="...")
- Open the Airflow UI and inspect how the data flows between tasks, including task logs and dependencies

See also
- Continue to the next step: [Building a Simple Data Pipeline](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/pipeline.html)
- Learn more in the [TaskFlow API docs](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-taskflow.md) or continue below for Advanced TaskFlow Patterns
- Read about Airflow concepts in [Core Concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html)

## Advanced TaskFlow Patterns

Once you’re comfortable with the basics, here are a few powerful techniques you can try.
