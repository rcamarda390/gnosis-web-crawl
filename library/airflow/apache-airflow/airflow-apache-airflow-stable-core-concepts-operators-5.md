---
title: "Operators: Pre- and post-execute methods"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Operators: Pre- and post-execute methods."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators-4.md
---

# Operators

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Operators: Pre- and post-execute methods.

## Pre- and post-execute methods

The pre_execute and post_execute methods are called before and after the operator is executed, respectively.

For example, you can use the pre_execute method to elegantly determine if a task should be executed or not:

```
def _check_skipped(context: Any) -> None:
    """
    Check if a given task instance should be skipped if the `tasks_to_skip` Airflow Variable is a list that contains the task id.
    """
    tasks_to_skip = Variable.get("tasks_to_skip", deserialize_json=True)
    if context["task"].task_id in on_ice:
        raise AirflowSkipException("Task instance configured to be skipped by `tasks_to_skip` variable.")

@task(pre_execute=_check_skipped)
def test():
    """
    This task will be skipped if the `tasks_to_skip` Airflow Variable is set and contains the task id.
    """
    ...

```

post_execute can be used to clean up a temporary file or directory that was created by the operator.

The pre_execute and post_execute methods include the task instance’s context as a parameter.

## Difference between pre-/post-execute and setup/teardown

The pre_execute and post_execute methods are called before and after the operator is executed at the individual task instance level. Setup and teardown are special tasks that are used to before setup or cleanup operations before and after multiple task instances are executed within a Dag run.
