---
title: "FAQ: Do Macros resolve in another Jinja template?"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/faq.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use FAQ: Do Macros resolve in another Jinja template?."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-7.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-9.md
---

# FAQ

> Source: https://airflow.apache.org/docs/apache-airflow/stable/faq.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FAQ: Do Macros resolve in another Jinja template?.

## Do Macros resolve in another Jinja template?

It is not possible to render [Macros](https://jinja.palletsprojects.com/en/3.1.x/templates/#macros) or any Jinja template within another Jinja template. This is commonly attempted in user_defined_macros.

```
dag = DAG(
    # ...
    user_defined_macros={"my_custom_macro": "day={{ ds }}"}
)

bo = BashOperator(task_id="my_task", bash_command="echo {{ my_custom_macro }}", dag=dag)

```

This will echo “day={{ ds }}” instead of “day=2020-01-01” for a Dag run with a data_interval_start of 2020-01-01 00:00:00.

```
bo = BashOperator(task_id="my_task", bash_command="echo day={{ ds }}", dag=dag)

```

By using the ds macros directly in the template_field, the rendered value results in “day=2020-01-01”.

## Why next_ds or prev_ds might not contain expected values?

- When scheduling Dag, the next_ds next_ds_nodash prev_ds prev_ds_nodash are calculated using logical_date and the Dag’s schedule (if applicable). If you set schedule as None or @once, the next_ds, next_ds_nodash, prev_ds, prev_ds_nodash values will be set to None.
- When manually triggering Dag, the schedule will be ignored, and prev_ds == next_ds == ds.

## Task execution interactions

### What does TemplateNotFound mean?

TemplateNotFound errors are usually due to misalignment with user expectations when passing path to operator that trigger Jinja templating. A common occurrence is with [BashOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/bash/index.html#airflow.providers.standard.operators.bash.BashOperator).

Another commonly missed fact is that the files are resolved relative to where the pipeline file lives. You can add other directories to the template_searchpath of the Dag object to allow for other non-relative location.

### How to trigger tasks based on another task’s failure?

For tasks that are related through dependency, you can set the trigger_rule to TriggerRule.ALL_FAILED if the task execution depends on the failure of ALL its upstream tasks or TriggerRule.ONE_FAILED for just one of the upstream task.

```
import pendulum

from airflow.sdk import dag, task
from airflow.exceptions import AirflowException
from airflow.utils.trigger_rule import TriggerRule

@task()
def a_func():
    raise AirflowException

@task(
    trigger_rule=TriggerRule.ALL_FAILED,
)
def b_func():
    pass

@dag(schedule="@once", start_date=pendulum.datetime(2021, 1, 1, tz="UTC"))
def my_dag():
    a = a_func()
    b = b_func()

    a >> b

dag = my_dag()

```

See [Trigger Rules](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md) for more information.

If the tasks are not related by dependency, you will need to [build a custom Operator](https://airflow.apache.org/docs/apache-airflow/stable/howto/custom-operator.html#custom-operator).

## Airflow UI

### Why did my task fail with no logs in the UI?

Logs are [typically served when a task reaches a terminal state](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/logging-monitoring/logging-tasks.html#serving-worker-trigger-logs). Sometimes, a task’s normal lifecycle is disrupted, and the task’s worker is unable to write the task’s logs. This typically happens for one of two reasons:
1. [Task Instance Heartbeat Timeout](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md).
1. Tasks failed after getting stuck in queued (Airflow 2.6.0+). Tasks that are in queued for longer than [scheduler.task_queued_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-task-queued-timeout) will be marked as failed, and there will be no task logs in the Airflow UI.

Setting retries for each task drastically reduces the chance that either of these problems impact a workflow.

### How do I stop the sync perms happening multiple times per webserver?

Set the value of [fab] update_fab_perms configuration in airflow.cfg to False.

### Why did changing the Dag scheduling state fail?

If activating, draining, or pausing a Dag fails, the scheduling-state control reverts to its previous state. Try the action again, or check the console or API server logs if the issue recurs.
