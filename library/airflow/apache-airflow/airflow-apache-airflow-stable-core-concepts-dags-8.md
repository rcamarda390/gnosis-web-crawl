---
title: "Dags: TaskGroups"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags: TaskGroups."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-7.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-9.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags: TaskGroups.

## TaskGroups

A TaskGroup can be used to organize tasks into hierarchical groups in Graph view. It is useful for creating repeating patterns and cutting down visual clutter.

Tasks in TaskGroups live on the same original Dag, and honor all the Dag settings and pool configurations.

See also

API reference for [TaskGroup](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.TaskGroup) and task_group

Dependency relationships can be applied across all tasks in a TaskGroup with the >> and << operators. For example, the following code puts task1 and task2 in TaskGroup group1 and then puts both tasks upstream of task3:

```
 from airflow.sdk import task_group

 @task_group()
 def group1():
     task1 = EmptyOperator(task_id="task1")
     task2 = EmptyOperator(task_id="task2")

 task3 = EmptyOperator(task_id="task3")

 group1() >> task3

```

TaskGroup also supports default_args like Dag, it will overwrite the default_args in Dag level:

```
import datetime

from airflow.sdk import DAG
from airflow.sdk import task_group
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.empty import EmptyOperator

with DAG(
    dag_id="dag1",
    start_date=datetime.datetime(2016, 1, 1),
    schedule="@daily",
    default_args={"retries": 1},
):

    @task_group(default_args={"retries": 3})
    def group1():
        """This docstring will become the tooltip for the TaskGroup."""
        task1 = EmptyOperator(task_id="task1")
        task2 = BashOperator(task_id="task2", bash_command="echo Hello World!", retries=2)
        print(task1.retries)  # 3
        print(task2.retries)  # 2

```

If you want to see a more advanced use of TaskGroup, you can look at the example_task_group_decorator.py example Dag that comes with Airflow.

Note

By default, child tasks/TaskGroups have their IDs prefixed with the group_id of their parent TaskGroup. This helps to ensure uniqueness of group_id and task_id throughout the Dag.

## TaskGroups (cont. 1)

To disable the prefixing, pass prefix_group_id=False when creating the TaskGroup, but note that you will now be responsible for ensuring every single task and group has a unique ID of its own.

Note

When using the @task_group decorator, the decorated-function’s docstring will be used as the TaskGroups tooltip in the UI except when a tooltip value is explicitly supplied.

#### Cyclic TaskGroup dependencies

Deprecated since version 3.4.0: Dags with cyclic TaskGroup dependencies are planned to fail Dag parsing from Airflow 3.5.

When each TaskGroup is treated as a single unit, a TaskGroup and its siblings must not depend on each other in a cycle. A dependency into or out of any task in a group counts as a dependency of the whole group. This can make a group both upstream and downstream of a sibling, although no task-level dependency forms a cycle:

```
with TaskGroup("group1"):
    a1 = EmptyOperator(task_id="a1")
    a2 = EmptyOperator(task_id="a2")

with TaskGroup("group2"):
    b1 = EmptyOperator(task_id="b1")
    b2 = EmptyOperator(task_id="b2")

a1 >> b1  # group2 depends on group1
b2 >> a2  # group1 depends on group2

```

A path that leaves a TaskGroup and comes back into it also forms a cycle, even when the tasks inside the group are ordered directly as well:

```
with TaskGroup("group"):
    a = EmptyOperator(task_id="a")
    b = EmptyOperator(task_id="b")
    a >> b

bridge = EmptyOperator(task_id="bridge")

a >> bridge >> b  # group -> bridge -> group

```

This includes a setup and teardown pair inside a TaskGroup with the work they wrap outside it. This is intended: a TaskGroup that holds a setup and its teardown must also hold the tasks between them.

```
with TaskGroup("cluster"):
    create = EmptyOperator(task_id="create")
    delete = EmptyOperator(task_id="delete")

work = EmptyOperator(task_id="work")

create >> work >> delete.as_teardown(setups=create)  # cluster -> work -> cluster

```
