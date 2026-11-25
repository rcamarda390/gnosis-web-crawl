---
title: "Dags: Trigger Rules (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags: Trigger Rules (cont. 1)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-6.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-8.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags: Trigger Rules (cont. 1).

## Trigger Rules (cont. 1)

The removed [Task Instance state](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) means a task has vanished from the Dag since the run started. For trigger rules, removed is a terminal state: it counts toward “done” for rules like all_done, all_done_setup_success, and all_done_min_one_success, but it does not count as success, failed, upstream_failed, or skipped. For dynamically mapped tasks, removed upstream map indexes are also subtracted from the failure counts of all_success, all_failed, none_failed, none_failed_min_one_success, and all_done_min_one_success.

You can also combine this with the Depends On Past functionality if you wish.

Note

It’s important to be aware of the interaction between trigger rules and skipped tasks, especially tasks that are skipped as part of a branching operation. You almost never want to use all_success or all_failed downstream of a branching operation.

Skipped tasks will cascade through trigger rules all_success and all_failed, and cause them to skip as well. Consider the following Dag:

```
# dags/branch_without_trigger.py
import pendulum

from airflow.sdk import task
from airflow.sdk import DAG
from airflow.providers.standard.operators.empty import EmptyOperator

dag = DAG(
    dag_id="branch_without_trigger",
    schedule="@once",
    start_date=pendulum.datetime(2019, 2, 28, tz="UTC"),
)

run_this_first = EmptyOperator(task_id="run_this_first", dag=dag)

@task.branch(task_id="branching")
def do_branching():
    return "branch_a"

branching = do_branching()

branch_a = EmptyOperator(task_id="branch_a", dag=dag)
follow_branch_a = EmptyOperator(task_id="follow_branch_a", dag=dag)

branch_false = EmptyOperator(task_id="branch_false", dag=dag)

join = EmptyOperator(task_id="join", dag=dag)

run_this_first >> branching
branching >> branch_a >> follow_branch_a >> join
branching >> branch_false >> join

```

## Trigger Rules (cont. 2)

join is downstream of follow_branch_a and branch_false. The join task will show up as skipped because its trigger_rule is set to all_success by default, and the skip caused by the branching operation cascades down to skip a task marked as all_success.

By setting trigger_rule to none_failed_min_one_success in the join task, we can instead get the intended behaviour:

## Setup and teardown

In data workflows it’s common to create a resource (such as a compute resource), use it to do some work, and then tear it down. Airflow provides setup and teardown tasks to support this need.

Please see main article [Setup and Teardown](https://airflow.apache.org/docs/apache-airflow/stable/howto/setup-and-teardown.html) for details on how to use this feature.

## Dynamic Dags

Since a Dag is defined by Python code, there is no need for it to be purely declarative; you are free to use loops, functions, and more to define your Dag.

For example, here is a Dag that uses a for loop to define some tasks:

```
 with DAG("loop_example", ...):
     first = EmptyOperator(task_id="first")
     last = EmptyOperator(task_id="last")

     options = ["branch_a", "branch_b", "branch_c", "branch_d"]
     for option in options:
         t = EmptyOperator(task_id=option)
         first >> t >> last

```

In general, we advise you to try and keep the topology (the layout) of your Dag tasks relatively stable; dynamic Dags are usually better used for dynamically loading configuration options or changing operator options.

## Dag Visualization

If you want to see a visual representation of a Dag, you have two options:
- You can load up the Airflow UI, navigate to your Dag, and select “Graph”
- You can run airflow dags show, which renders it out as an image file

We generally recommend you use the Graph view, as it will also show you the state of all the [Task Instances](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) within any Dag Run you select.

Of course, as you develop out your Dags they are going to get increasingly complex, so we provide a few ways to modify these Dag views to make them easier to understand.
