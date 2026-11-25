---
title: "Airflow 101: Building Your First Workflow: Understanding the Dag Definition File"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Airflow 101: Building Your First Workflow: Understanding the Dag Definition File."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals-3.md
---

# Airflow 101: Building Your First Workflow

> Source: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Airflow 101: Building Your First Workflow: Understanding the Dag Definition File.

## Understanding the Dag Definition File

Think of the Airflow Python script as a configuration file that lays out the structure of your Dag in code. The actual tasks you define here run in a different environment, which means this script isn’t meant for data processing. Its main job is to define the Dag object, and it needs to evaluate quickly since the Dag File Processor checks it regularly for any changes.

## Importing Modules

To get started, we need to import the necessary libraries. This is a typical first step in any Python script.

airflow/example_dags/tutorial.py

```
import textwrap
from datetime import datetime, timedelta

# Operators; we need this to operate!
from airflow.providers.standard.operators.bash import BashOperator

# The DAG object; we'll need this to instantiate a DAG
from airflow.sdk import DAG

```

For more details on how Python and Airflow handle modules, check out [Modules Management](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/modules_management.html).

## Setting Default Arguments

When creating a Dag and its tasks, you can either pass arguments directly to each task or define a set of default parameters in a dictionary. The latter approach is usually more efficient and cleaner.

airflow/example_dags/tutorial.py

```
# These args will get passed on to each operator
# You can override them on a per-task basis during operator initialization
default_args={
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
    # 'queue': 'bash_queue',
    # 'pool': 'backfill',
    # 'priority_weight': 10,
    # 'end_date': datetime(2016, 1, 1),
    # 'wait_for_downstream': False,
    # 'execution_timeout': timedelta(seconds=300),
    # 'on_failure_callback': some_function, # or list of functions
    # 'on_success_callback': some_other_function, # or list of functions
    # 'on_retry_callback': another_function, # or list of functions
    # 'sla_miss_callback': yet_another_function, # or list of functions
    # 'on_skipped_callback': another_function, #or list of functions
    # 'trigger_rule': 'all_success'
},

```

If you want to dive deeper into the parameters of the BaseOperator, take a look at the documentation for [airflow.sdk.BaseOperator](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.BaseOperator) documentation.

## Creating a Dag

Next, we’ll need to create a Dag object to house our tasks. We’ll provide a unique identifier for the Dag, known as the dag_id, and specify the default arguments we just defined. We’ll also set a schedule for our Dag to run every day.

airflow/example_dags/tutorial.py

```
with DAG(
    "tutorial",
    # These args will get passed on to each operator
    # You can override them on a per-task basis during operator initialization
    default_args={
        "depends_on_past": False,
        "retries": 1,
        "retry_delay": timedelta(minutes=5),
        # 'queue': 'bash_queue',
        # 'pool': 'backfill',
        # 'priority_weight': 10,
        # 'end_date': datetime(2016, 1, 1),
        # 'wait_for_downstream': False,
        # 'execution_timeout': timedelta(seconds=300),
        # 'on_failure_callback': some_function, # or list of functions
        # 'on_success_callback': some_other_function, # or list of functions
        # 'on_retry_callback': another_function, # or list of functions
        # 'sla_miss_callback': yet_another_function, # or list of functions
        # 'on_skipped_callback': another_function, #or list of functions
        # 'trigger_rule': 'all_success'
    },
    description="A simple tutorial DAG",
    schedule=timedelta(days=1),
    start_date=datetime(2021, 1, 1),
    catchup=False,
    tags=["example"],
) as dag:

```
