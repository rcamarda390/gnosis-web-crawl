---
title: "Dags: Dag Auto-pausing (Experimental)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags: Dag Auto-pausing (Experimental)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-12.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags: Dag Auto-pausing (Experimental).

## Dag Auto-pausing (Experimental)

Dags can be configured to be auto-paused as well. There is a Airflow configuration which allows for automatically disabling of a Dag if it fails for N number of times consecutively.
- [max_consecutive_failed_dag_runs_per_dag](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-max-consecutive-failed-dag-runs-per-dag)

we can also provide and override these configuration from Dag argument:
- max_consecutive_failed_dag_runs: Overrides [max_consecutive_failed_dag_runs_per_dag](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-max-consecutive-failed-dag-runs-per-dag).

## Deadline Alerts

Added in version 3.1.

Deadline Alerts allow you to set time thresholds for your Dag runs and automatically respond when those thresholds are exceeded. You can set deadlines relative to a fixed datetime, use one of the available calculated references (like Dag queue time or start time), or implement your own custom reference. When a deadline is exceeded, it triggers a callback which can notify you or take other actions.

Here’s a simple example using the existing email Notifier:

```
from datetime import timedelta
from airflow.sdk import DAG
from airflow.providers.smtp.notifications.smtp import SmtpNotifier
from airflow.sdk.definitions.deadline import DeadlineAlert, DeadlineReference

with DAG(
    dag_id="email_deadline",
    deadline=DeadlineAlert(
        reference=DeadlineReference.DAGRUN_QUEUED_AT,
        interval=timedelta(minutes=30),
        callback=SmtpNotifier(
            to="team@example.com",
            subject="🚨 Dag {{ dag_run.dag_id }} missed deadline at {{ deadline.deadline_time }}",
            html_content="The Dag Run {{ dag_run.dag_run_id }} has been running for more than 30 minutes since being queued.",
        ),
    ),
):
    EmptyOperator(task_id="task1")

```

This example will send an email notification if the Dag hasn’t finished 30 minutes after it was queued.

For more information on implementing and configuring Deadline Alerts, see [Deadline Alerts](https://airflow.apache.org/docs/apache-airflow/stable/howto/deadline-alerts.html).

## Testing a Dag

In order to verify the syntax/functionality of Dag code, there is a handy option available.

dag objects have a test() function, which can be invoked either directly or within a test suite.

### Simulated dag run

A simplest way to check validity of a dag is to use the following snippet at the end of the dag definition module:

```
if __name__ == "__main__":
    dag.test()

```

and execute the module as a Python script (assuming sufficient environment such as AIRFLOW_HOME is provided).

The dag.test() call will invoke a simulated execution flow, similar to a LocalExecutor execution session, and run the Dag contents as in an Airflow submission.

### Real execution flow

In case you would like to test the Dag against a real Airflow Executor, the same mechanism can be used. Addressing the call with the use_executor flag, the Airflow Executor of currently applied Airflow Configuration will be invoked, and run the workloads of the Dag.

```
dag.test(use_executor=True)

```

Using the call within a pytest test suite, you may benefit of the Airflow pytest plugin’s conf_vars fixture, that allows easy alternation of pre-defined configuration values.
