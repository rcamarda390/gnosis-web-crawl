---
title: "Pythonic Dags with the TaskFlow API"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Pythonic Dags with the TaskFlow API."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow-2.md
---

# Pythonic Dags with the TaskFlow API

> Source: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pythonic Dags with the TaskFlow API.

In the first tutorial, you built your first Airflow Dag using traditional Operators like BashOperator. Now let’s look at a more modern and Pythonic way to write workflows using the TaskFlow API — introduced in Airflow 2.0.

The TaskFlow API is designed to make your code simpler, cleaner, and easier to maintain. You write plain Python functions, decorate them, and Airflow handles the rest — including task creation, dependency wiring, and passing data between tasks.

In this tutorial, we’ll create a simple ETL pipeline — Extract → Transform → Load using the TaskFlow API. Let’s dive in!

## The Big Picture: A TaskFlow Pipeline

Here’s what the full pipeline looks like using TaskFlow. Don’t worry if some of it looks unfamiliar — we’ll break it down step-by-step.

airflow/example_dags/tutorial_taskflow_api.py

## The Big Picture: A TaskFlow Pipeline (cont. 1)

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

## Step 1: Define the Dag

Just like before, your Dag is a Python script that Airflow loads and parses. But this time, we’re using the @dag decorator to define it.

airflow/example_dags/tutorial_taskflow_api.py

```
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

```

To make this Dag discoverable by Airflow, we can call the Python function that was decorated with @dag:

airflow/example_dags/tutorial_taskflow_api.py

```
tutorial_taskflow_api()

```

Changed in version 2.4: If you’re using the @dag decorator or defining your Dag in a with block, you no longer need to assign it to a global variable. Airflow will find it automatically.

You can visualize your Dag in the Airflow UI! Once your Dag is loaded, navigate to the Graph View to see how tasks are connected.
