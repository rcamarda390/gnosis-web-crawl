---
title: "FAQ: How to improve Dag performance?"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/faq.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use FAQ: How to improve Dag performance?."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-3.md
---

# FAQ

> Source: https://airflow.apache.org/docs/apache-airflow/stable/faq.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FAQ: How to improve Dag performance?.

## How to improve Dag performance?

There are some Airflow configurations to allow for a larger scheduling capacity and frequency:
- [parallelism](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-parallelism)
- [max_active_tasks_per_dag](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-max-active-tasks-per-dag)
- [max_active_runs_per_dag](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-max-active-runs-per-dag)

Dags have configurations that improve efficiency:
- max_active_tasks: Overrides [max_active_tasks_per_dag](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-max-active-tasks-per-dag).
- max_active_runs: Overrides [max_active_runs_per_dag](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-max-active-runs-per-dag).

Operators or tasks also have configurations that improve efficiency and scheduling priority:
- max_active_tis_per_dag: This parameter controls the number of concurrent running task instances across dag_runs per task.
- pool: See [Pools](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/pools.html#concepts-pool).
- priority_weight: See [Priority Weights](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/priority-weight.html#concepts-priority-weight).
- queue: See [Queues](https://airflow.apache.org/docs/apache-airflow-providers-celery/stable/celery_executor.html#celery-executor-queue) for CeleryExecutor deployments only.

## How to reduce Dag scheduling latency / task delay?

Airflow 2.0 has low Dag scheduling latency out of the box (particularly when compared with Airflow 1.10.x), however, if you need more throughput you can [start multiple schedulers](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/scheduler.html#scheduler-ha).

## How do I trigger tasks based on another task’s failure?

You can achieve this with [Trigger Rules](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md).

## How to control Dag file parsing timeout for different Dag files?

(only valid for Airflow >= 2.3.0)

You can add a get_dagbag_import_timeout function in your airflow_local_settings.py which gets called right before a Dag file is parsed. You can return different timeout value based on the Dag file. When the return value is less than or equal to 0, it means no timeout during the Dag parsing.

airflow_local_settings.py

```
 def get_dagbag_import_timeout(dag_file_path: str) -> Union[int, float]:
     """
     This setting allows to dynamically control the Dag file parsing timeout.

     It is useful when there are a few Dag files requiring longer parsing times, while others do not.
     You can control them separately instead of having one value for all Dag files.

     If the return value is less than or equal to 0, it means no timeout during the Dag parsing.
     """
     if "slow" in dag_file_path:
         return 90
     if "no-timeout" in dag_file_path:
         return 0
     return conf.getfloat("core", "DAGBAG_IMPORT_TIMEOUT")

```

See [Configuring local settings](https://airflow.apache.org/docs/apache-airflow/stable/howto/set-config.html#set-config-configuring-local-settings) for details on how to configure local settings.
