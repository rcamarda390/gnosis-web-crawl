---
title: "Best Practices: How to check if my code is “top-level” code"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: How to check if my code is “top-level” code."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-4.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: How to check if my code is “top-level” code.

## How to check if my code is “top-level” code

In order to understand whether your code is “top-level” or not you need to understand a lot of intricacies of how parsing Python works. In general, when Python parses the python file it executes the code it sees, except (in general) internal code of the methods that it does not execute.

It has a number of special cases that are not obvious - for example top-level code also means any code that is used to determine default values of methods.

However, there is an easy way to check whether your code is “top-level” or not. You simply need to parse your code and see if the piece of code gets executed.

Imagine this code:

```
from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
import pendulum

def get_task_id():
    return "print_array_task"  # <- is that code going to be executed?

def get_array():
    return [1, 2, 3]  # <- is that code going to be executed?

with DAG(
    dag_id="example_python_operator",
    schedule=None,
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    tags=["example"],
) as dag:
    operator = PythonOperator(
        task_id=get_task_id(),
        python_callable=get_array,
        dag=dag,
    )

```

What you can do to check it is add some print statements to the code you want to check and then run python <my_dag_file>.py.

```
from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator
import pendulum

def get_task_id():
    print("Executing 1")
    return "print_array_task"  # <- is that code going to be executed? YES

def get_array():
    print("Executing 2")
    return [1, 2, 3]  # <- is that code going to be executed? NO

with DAG(
    dag_id="example_python_operator",
    schedule=None,
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    tags=["example"],
) as dag:
    operator = PythonOperator(
        task_id=get_task_id(),
        python_callable=get_array,
        dag=dag,
    )

```

## How to check if my code is “top-level” code (cont. 1)

When you execute that code you will see:

```
[Breeze:3.11.16] root@cf85ab34571e:/opt/airflow# python /files/test_python.py
Executing 1

```

This means that the get_array is not executed as top-level code, but get_task_id is.

## Code Quality and Linting

Maintaining high code quality is essential for the reliability and maintainability of your Airflow workflows. The following points summarize how this relates to Ruff:
1. This page documents Airflow best practices. Some of those practices are also supported by Ruff AIR rules, which help detect and enforce Airflow-specific best practices, including deprecated patterns and migration issues. The full list is available in [Airflow (AIR)](https://docs.astral.sh/ruff/rules/#airflow-air).
1. If you want to suggest a new Airflow best practice and add a matching Ruff AIR rule, follow the contributor process described in [Proposing Airflow Best Practices and Ruff AIR Rules](https://github.com/apache/airflow/blob/main/contributing-docs/24_proposing_best_practices_and_air_rules.rst).

## Installing and Using ruff

1. Installation: Install ruff using pip:

```
pip install "ruff>=0.17.3"

```

1. Running ruff: Execute ruff to check your Dags for potential issues:

```
ruff check dags/ --select AIR3

```

This command will analyze your Dags located in the dags/ directory and report any issues related to the specified rules.
