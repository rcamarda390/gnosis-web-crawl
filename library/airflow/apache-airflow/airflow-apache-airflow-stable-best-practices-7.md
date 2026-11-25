---
title: "Best Practices: Example of watcher pattern with trigger rules (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Example of watcher pattern with trigger rules (cont. 1)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-6.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-8.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Example of watcher pattern with trigger rules (cont. 1).

## Example of watcher pattern with trigger rules (cont. 1)

```
from datetime import datetime

from airflow.sdk import DAG
from airflow.sdk import task
from airflow.exceptions import AirflowException
from airflow.providers.standard.operators.bash import BashOperator
from airflow.utils.trigger_rule import TriggerRule

@task(trigger_rule=TriggerRule.ONE_FAILED, retries=0)
def watcher():
    raise AirflowException("Failing task because one or more upstream tasks failed.")

with DAG(
    dag_id="watcher_example",
    schedule="@once",
    start_date=datetime(2021, 1, 1),
    catchup=False,
) as dag:
    failing_task = BashOperator(task_id="failing_task", bash_command="exit 1", retries=0)
    passing_task = BashOperator(task_id="passing_task", bash_command="echo passing_task")
    teardown = BashOperator(
        task_id="teardown",
        bash_command="echo teardown",
        trigger_rule=TriggerRule.ALL_DONE,
    )

    failing_task >> passing_task >> teardown
    list(dag.tasks) >> watcher()

```

The visual representation of this Dag after execution looks like this:

We have several tasks that serve different purposes:
- failing_task always fails,
- passing_task always succeeds (if executed),
- teardown is always triggered (regardless the states of the other tasks) and it should always succeed,
- watcher is a downstream task for each other task, i.e. it will be triggered when any task fails and thus fail the whole Dag Run, since it’s a leaf task.

## Example of watcher pattern with trigger rules (cont. 2)

It’s important to note, that without watcher task, the whole Dag Run will get the success state, since the only failing task is not the leaf task, and the teardown task will finish with success. If we want the watcher to monitor the state of all tasks, we need to make it dependent on all of them separately. Thanks to this, we can fail the Dag Run if any of the tasks fail. Note that the watcher task has a trigger rule set to "one_failed". On the other hand, without the teardown task, the watcher task will not be needed, because failing_task will propagate its failed state to downstream task passed_task and the whole Dag Run will also get the failed status.

## Using AirflowClusterPolicySkipDag exception in cluster policies to skip specific Dags

Added in version 2.7.

Airflow Dags can usually be deployed and updated with the specific branch of Git repository via git-sync. But, when you have to run multiple Airflow clusters for some operational reasons, it’s very cumbersome to maintain multiple Git branches. Especially, you have some difficulties when you need to synchronize two separate branches(like prod and beta) periodically with proper branching strategy.
- cherry-pick is too cumbersome to maintain Git repository.
- hard-reset is not recommended way for GitOps

So, you can consider connecting multiple Airflow clusters with same Git branch (like main), and maintaining those with different environment variables and different connection configurations with same connection_id. you can also raise [AirflowClusterPolicySkipDag](https://airflow.apache.org/docs/apache-airflow/stable/_api/airflow/exceptions/index.html#airflow.exceptions.AirflowClusterPolicySkipDag) exception on the cluster policy, to load specific Dags to DagBag on the specific Airflow deployment only, if needed.

```
def dag_policy(dag: DAG):
    """Skipping the Dag with `only_for_beta` tag."""

    if "only_for_beta" in dag.tags:
        raise AirflowClusterPolicySkipDag(
            f"Dag {dag.dag_id} is not loaded on the production cluster, due to `only_for_beta` tag."
        )

```

The example above, shows the dag_policy code snippet to skip the Dag depending on the tags it has.
