---
title: "Pythonic Dags with the TaskFlow API: Reusing Decorated Tasks"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Pythonic Dags with the TaskFlow API: Reusing Decorated Tasks."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow-5.md
---

# Pythonic Dags with the TaskFlow API

> Source: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pythonic Dags with the TaskFlow API: Reusing Decorated Tasks.

## Reusing Decorated Tasks

You can reuse decorated tasks across multiple Dags or Dag runs. This is especially useful for common logic like reusable utilities or shared business rules. Use .override() to customize task metadata like task_id or retries.

```
start = add_task.override(task_id="start")(1, 2)

```

You can even import decorated tasks from a shared module.

## Handling Conflicting Dependencies

Sometimes tasks require different Python dependencies than the rest of your Dag — for example, specialized libraries or system-level packages. TaskFlow supports multiple execution environments to isolate those dependencies.

Dynamically Created Virtualenv

Creates a temporary virtualenv at task runtime. Great for experimental or dynamic tasks, but may have cold start overhead.

airflow/providers/standard/example_dags/example_python_decorator.py

```
@task.virtualenv(
    task_id="virtualenv_python", requirements=["colorama==0.4.0"], system_site_packages=False
)
def callable_virtualenv():
    """
    Example function that will be performed in a virtual environment.

    Importing at the module level ensures that it will not attempt to import the
    library before it is installed.
    """
    from time import sleep

    from colorama import Back, Fore, Style

    print(Fore.RED + "some red text")
    print(Back.GREEN + "and with a green background")
    print(Style.DIM + "and in dim text")
    print(Style.RESET_ALL)
    for _ in range(4):
        print(Style.DIM + "Please wait...", flush=True)
        sleep(1)
    print("Finished")

virtualenv_task = callable_virtualenv()

```

External Python Environment

Executes the task using a pre-installed Python interpreter — ideal for consistent environments or shared virtualenvs.

airflow/providers/standard/example_dags/example_python_decorator.py

## Handling Conflicting Dependencies (cont. 1)

```
@task.external_python(task_id="external_python", python=PATH_TO_PYTHON_BINARY)
def callable_external_python():
    """
    Example function that will be performed in a virtual environment.

    Importing at the module level ensures that it will not attempt to import the
    library before it is installed.
    """
    import sys
    from time import sleep

    print(f"Running task via {sys.executable}")
    print("Sleeping")
    for _ in range(4):
        print("Please wait...", flush=True)
        sleep(1)
    print("Finished")

external_python_task = callable_external_python()

```

Docker Environment

Runs your task in a Docker container. Useful for packaging everything the task needs — but requires Docker to be available on your worker.

/opt/airflow/providers/docker/tests/system/docker/example_taskflow_api_docker_virtualenv.py

```
@task.docker(image="python:3.9-slim-bookworm", multiple_outputs=True)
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

```

Note

Requires Airflow 2.2 and the Docker provider.

KubernetesPodOperator

Runs your task inside a Kubernetes pod, fully isolated from the main Airflow environment. Ideal for large tasks or tasks requiring custom runtimes.

/opt/airflow/providers/cncf/kubernetes/tests/system/cncf/kubernetes/example_kubernetes_decorator.py
