---
title: "Pythonic Dags with the TaskFlow API: Handling Conflicting Dependencies (cont. 2)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Pythonic Dags with the TaskFlow API: Handling Conflicting Dependencies (cont. 2)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow-4.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow-6.md
---

# Pythonic Dags with the TaskFlow API

> Source: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/taskflow.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Pythonic Dags with the TaskFlow API: Handling Conflicting Dependencies (cont. 2).

## Handling Conflicting Dependencies (cont. 2)

```
@task.kubernetes(
    image="python:3.9-slim-buster",
    name="k8s_test",
    namespace="default",
    in_cluster=False,
    config_file="/path/to/.kube/config",
)
def execute_in_k8s_pod():
    import time

    print("Hello from k8s pod")
    time.sleep(2)

@task.kubernetes(image="python:3.9-slim-buster", namespace="default", in_cluster=False)
def print_pattern():
    n = 5
    for i in range(n):
        # inner loop to handle number of columns
        # values changing acc. to outer loop
        for _ in range(i + 1):
            # printing stars
            print("* ", end="")

        # ending line after each row
        print("\r")

execute_in_k8s_pod_instance = execute_in_k8s_pod()
print_pattern_instance = print_pattern()

execute_in_k8s_pod_instance >> print_pattern_instance

```

Note

Requires Airflow 2.4 and the Kubernetes provider.

## Using Sensors

Use @task.sensor to build lightweight, reusable sensors using Python functions. These support both poke and reschedule modes.

airflow/providers/standard/example_dags/example_sensor_decorator.py

```

import pendulum

from airflow.sdk import PokeReturnValue, dag, task
@dag(
    schedule=None,
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    tags=["example"],
)
def example_sensor_decorator():
    # Using a sensor operator to wait for the upstream data to be ready.
    @task.sensor(poke_interval=60, timeout=3600, mode="reschedule")
    def wait_for_upstream() -> PokeReturnValue:
        return PokeReturnValue(is_done=True, xcom_value="xcom_value")
    @task
    def dummy_operator() -> None:
        pass
    wait_for_upstream() >> dummy_operator()
tutorial_etl_dag = example_sensor_decorator()

```

## Mixing with Traditional Tasks

You can combine decorated tasks with classic Operators. This is helpful when using community providers or when migrating incrementally to TaskFlow.

You can chain TaskFlow and traditional tasks using >> or pass data using the .output attribute.

## Templating in TaskFlow

Like traditional tasks, decorated TaskFlow functions support templated arguments — including loading content from files or using runtime parameters.

When running your callable, Airflow will pass a set of keyword arguments that can be used in your function. This set of kwargs correspond exactly to what you can use in your Jinja templates. For this to work, you can add context keys you would like to receive in the function as keyword arguments.

For example, the callable in the code block below will get values of the ti and next_ds context variables:

```
@task
def my_python_callable(*, ti, next_ds):
    pass

```

You can also choose to receive the entire context with **kwargs. Note that this can incur a slight performance penalty since Airflow will need to expand the entire context that likely contains many things you don’t actually need. It is therefore more recommended for you to use explicit arguments, as demonstrated in the previous paragraph.

```
@task
def my_python_callable(**kwargs):
    ti = kwargs["ti"]
    next_ds = kwargs["next_ds"]

```

Also, sometimes you might want to access the context somewhere deep in the stack, but you do not want to pass the context variables from the task callable. You can still access execution context via the get_current_context method.

```
from airflow.sdk import get_current_context

def some_function_in_your_library():
    context = get_current_context()
    ti = context["ti"]

```

Arguments passed to decorated functions are automatically templated. You can also template file using templates_exts:

```
@task(templates_exts=[".sql"])
def read_sql(sql): ...

```

## Conditional Execution

Use @task.run_if() or @task.skip_if() to control whether a task runs based on dynamic conditions at runtime — without altering your Dag structure.

```
@task.run_if(lambda ctx: ctx["task_instance"].task_id == "run")
@task.bash()
def echo():
    return "echo 'run'"

```
