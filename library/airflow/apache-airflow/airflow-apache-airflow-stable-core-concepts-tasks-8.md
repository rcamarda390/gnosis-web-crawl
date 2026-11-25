---
title: "Tasks: Task Instance Heartbeat Timeout"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Tasks: Task Instance Heartbeat Timeout."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-7.md
---

# Tasks

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tasks: Task Instance Heartbeat Timeout.

## Task Instance Heartbeat Timeout

No system runs perfectly, and task instances are expected to die once in a while.

TaskInstances may get stuck in a running state despite their associated jobs being inactive (for example if the TaskInstance’s worker ran out of memory). Such tasks were formerly known as zombie tasks. Airflow will find these periodically, clean them up, and mark the TaskInstance as failed or retry it if it has available retries. The TaskInstance’s heartbeat can timeout for many reasons, including:
- The Airflow worker ran out of memory and was OOMKilled.
- The Airflow worker failed its liveness probe, so the system (for example, Kubernetes) restarted the worker.
- The system (for example, Kubernetes) scaled down and moved an Airflow worker from one node to another.

### Reproducing task instance heartbeat timeouts locally

If you’d like to reproduce task instance heartbeat timeouts for development/testing processes, follow the steps below:
1. Set the below environment variables for your local Airflow setup (alternatively you could tweak the corresponding config values in airflow.cfg)

```
export AIRFLOW__SCHEDULER__TASK_INSTANCE_HEARTBEAT_SEC=600
export AIRFLOW__SCHEDULER__TASK_INSTANCE_HEARTBEAT_TIMEOUT=2
export AIRFLOW__SCHEDULER__TASK_INSTANCE_HEARTBEAT_TIMEOUT_DETECTION_INTERVAL=5

```

1. Have a Dag with a task that takes about 10 minutes to complete(i.e. a long-running task). For example, you could use the below Dag:

```
from airflow.sdk import dag
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime

@dag(start_date=datetime(2021, 1, 1), schedule="@once", catchup=False)
def sleep_dag():
    t1 = BashOperator(
        task_id="sleep_10_minutes",
        bash_command="sleep 600",
    )

sleep_dag()

```

Run the above Dag and wait for a while. The TaskInstance will be marked failed after <task_instance_heartbeat_timeout> seconds.

## Executor Configuration

Some [Executors](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor.md) allow optional per-task configuration - such as the KubernetesExecutor, which lets you set an image to run the task on.

This is achieved via the executor_config argument to a Task or Operator. Here’s an example of setting the Docker image for a task that will run on the KubernetesExecutor:

```
MyOperator(...,
    executor_config={
        "KubernetesExecutor":
            {"image": "myCustomDockerImage"}
    }
)

```

The settings you can pass into executor_config vary by executor, so read the [individual executor documentation](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor.md) in order to see what you can set.
