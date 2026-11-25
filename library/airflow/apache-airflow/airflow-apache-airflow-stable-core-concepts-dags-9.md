---
title: "Dags: TaskGroups (cont. 2)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags: TaskGroups (cont. 2)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-8.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-10.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags: TaskGroups (cont. 2).

## TaskGroups (cont. 2)

These Dags still parse and run, but features that act on a TaskGroup as a whole need an unambiguous order between groups. Parsing them emits a TaskGroupCycleDeprecationWarning and a Dag warning in the UI that name the TaskGroups and tasks involved. The warning lists at most five members of each cycle and at most ten cycles, with a count of the ones left out.

To remove the cycle, move tasks between TaskGroups, or out of them, so that each group depends on the others in one direction only. In the second example, move bridge into group, or move b out of it. In the setup and teardown example, move work into cluster.

Only Dags authored with the Python Task SDK are checked. Dags from the Go, Java and TypeScript SDKs are not checked yet.

To catch these Dags in CI, turn the warning into an error. The check runs when a Dag is added to a DagBag, so this works for a pytest test that loads your Dags into a DagBag and asserts there are no import errors, but not for one that only imports a Dag file:

```
pytest -W error::airflow.sdk.exceptions.TaskGroupCycleDeprecationWarning tests/test_dags.py

```

## Edge Labels

As well as grouping tasks into groups, you can also label the dependency edges between different tasks in the Graph view - this can be especially useful for branching areas of your Dag, so you can label the conditions under which certain branches might run.

To add labels, you can use them directly inline with the >> and << operators:

```
from airflow.sdk import Label

my_task >> Label("When empty") >> other_task

```

Or, you can pass a Label object to set_upstream/set_downstream:

```
from airflow.sdk import Label

my_task.set_downstream(other_task, Label("When empty"))

```

Here’s an example Dag which illustrates labeling different branches:

airflow/example_dags/example_branch_labels.py

```

with DAG(
    "example_branch_labels",
    schedule="@daily",
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    tags=["example"],
) as dag:
    ingest = EmptyOperator(task_id="ingest")
    analyse = EmptyOperator(task_id="analyze")
    check = EmptyOperator(task_id="check_integrity")
    describe = EmptyOperator(task_id="describe_integrity")
    error = EmptyOperator(task_id="email_error")
    save = EmptyOperator(task_id="save")
    report = EmptyOperator(task_id="report")

    ingest >> analyse >> check
    check >> Label("No errors") >> save >> report
    check >> Label("Errors found") >> describe >> error >> report

```
