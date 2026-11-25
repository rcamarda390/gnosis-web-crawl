---
title: "Dags"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-2.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags.

A Dag is a model that encapsulates everything needed to execute a workflow. Some Dag attributes include the following:
- Schedule: When the workflow should run.
- Tasks: [tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) are discrete units of work that are run on workers.
- Task Dependencies: The order and conditions under which [tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) execute.
- Callbacks: Actions to take when the entire workflow completes.
- Additional Parameters: And many other operational details.

Here’s a basic example Dag:

It defines four Tasks - A, B, C, and D - and dictates the order in which they have to run, and which tasks depend on what others. It will also say how often to run the Dag - maybe “every 5 minutes starting tomorrow”, or “every day since January 1st, 2020”.

The Dag itself doesn’t care about what is happening inside the tasks; it is merely concerned with how to execute them - the order to run them in, how many times to retry them, if they have timeouts, and so on.

Note

The term “DAG” comes from the mathematical concept “directed acyclic graph”, but the meaning in Airflow has evolved well beyond just the literal data structure associated with the mathematical DAG concept. Therefore it was decided to use the term Dag in Airflow.

## Declaring a Dag

There are three ways to declare a Dag - either you can use with statement (context manager), which will add anything inside it to the Dag implicitly:

```
 import datetime

 from airflow.sdk import DAG
 from airflow.providers.standard.operators.empty import EmptyOperator

 with DAG(
     dag_id="my_dag_name",
     start_date=datetime.datetime(2021, 1, 1),
     schedule="@daily",
 ):
     EmptyOperator(task_id="task")

```

Or, you can use a standard constructor, passing the Dag into any operators you use:

```
 import datetime

 from airflow.sdk import DAG
 from airflow.providers.standard.operators.empty import EmptyOperator

 my_dag = DAG(
     dag_id="my_dag_name",
     start_date=datetime.datetime(2021, 1, 1),
     schedule="@daily",
 )
 EmptyOperator(task_id="task", dag=my_dag)

```

Or, you can use the @dag decorator to turn a function into a Dag generator:

```
import datetime

from airflow.sdk import dag
from airflow.providers.standard.operators.empty import EmptyOperator

@dag(start_date=datetime.datetime(2021, 1, 1), schedule="@daily")
def generate_dag():
    EmptyOperator(task_id="task")

generate_dag()

```

Dags are nothing without [Tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) to run, and those will usually come in the form of either [Operators](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators.md), [Sensors](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/sensors.html) or [TaskFlow](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-taskflow.md).

## Task Dependencies

A Task/Operator does not usually live alone; it has dependencies on other tasks (those upstream of it), and other tasks depend on it (those downstream of it). Declaring these dependencies between tasks is what makes up the Dag structure.

There are two main ways to declare individual task dependencies. The recommended one is to use the >> and << operators:

```
first_task >> [second_task, third_task]
third_task << fourth_task

```

Or, you can also use the more explicit set_upstream and set_downstream methods:

```
first_task.set_downstream([second_task, third_task])
third_task.set_upstream(fourth_task)

```

There are also shortcuts to declaring more complex dependencies. If you want to make a list of tasks depend on another list of tasks, you can’t use either of the approaches above, so you need to use cross_downstream:

```
from airflow.sdk import cross_downstream

# Replaces
# [op1, op2] >> op3
# [op1, op2] >> op4
cross_downstream([op1, op2], [op3, op4])

```

And if you want to chain together dependencies, you can use chain:

```
from airflow.sdk import chain

# Replaces op1 >> op2 >> op3 >> op4
chain(op1, op2, op3, op4)

# You can also do it dynamically
chain(*[EmptyOperator(task_id=f"op{i}") for i in range(1, 6)])

```

Chain can also do pairwise dependencies for lists the same size (this is different from the cross dependencies created by cross_downstream!):

```
from airflow.sdk import chain

# Replaces
# op1 >> op2 >> op4 >> op6
# op1 >> op3 >> op5 >> op6
chain(op1, [op2, op3], [op4, op5], op6)

```
