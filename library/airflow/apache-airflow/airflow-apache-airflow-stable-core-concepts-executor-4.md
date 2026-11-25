---
title: "Executor: Workloads"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Executor: Workloads."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor-5.md
---

# Executor

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Executor: Workloads.

## Workloads

A workload in context of an Executor is the fundamental unit of execution for an executor. It represents a discrete operation or job that the executor runs on a worker. For example, it can run user code encapsulated in an Airflow task on a worker.

Example:

```
ExecuteTask(
    token="mock",
    ti=TaskInstanceDTO(
        id=UUID("4d828a62-a417-4936-a7a6-2b3fabacecab"),
        task_id="mock",
        dag_id="mock",
        run_id="mock",
        try_number=1,
        dag_version_id=UUID("4d828a62-a417-4936-a7a6-2b3fabacecab"),
        map_index=-1,
        pool_slots=1,
        queue="default",
        priority_weight=1,
        executor_config=None,
    ),
    dag_rel_path=PurePosixPath("mock.py"),
    bundle_info=BundleInfo(name="n/a", version="no matter"),
    log_path="mock.log",
    type="ExecuteTask",
)

```

## Important BaseExecutor Methods

These methods don’t require overriding to implement your own executor, but are useful to be aware of:
- heartbeat: The Airflow scheduler Job loop will periodically call heartbeat on the executor. This is one of the main points of interaction between the Airflow scheduler and the executor. This method updates some metrics, triggers newly queued tasks to execute and updates state of running/completed tasks.
- queue_workload: The Airflow Executor will call this method of the BaseExecutor to provide tasks to be run by the executor. The BaseExecutor simply adds the workloads (check section above to understand) to an internal list of queued workloads to run within the executor. All executors present in the repository use this method.
- get_event_buffer: The Airflow scheduler calls this method to retrieve the current state of the TaskInstances the executor is executing.
- has_task: The scheduler uses this BaseExecutor method to determine if an executor already has a specific task instance queued or running.
- send_callback: Sends any callbacks to the sink configured on the executor.

## Mandatory Methods to Implement

The following methods must be overridden at minimum to have your executor supported by Airflow:
- sync: Sync will get called periodically during executor heartbeats. Implement this method to update the state of the tasks which the executor knows about. Optionally, attempting to execute queued tasks that have been received from the scheduler.
- execute_async: Executes a workload asynchronously. This method is called (after a few layers) during executor heartbeat which is run periodically by the scheduler. In practice, this method often just enqueues tasks into an internal or external queue of tasks to be run (e.g. KubernetesExecutor). But can also execute the tasks directly as well (e.g. LocalExecutor). This will depend on the executor.
- _process_workloads: Processes a list of workloads that have been queued via queue_workload. This method is called during executor heartbeat and defines how the executor handles the execution of workloads (e.g., queuing them to workers, submitting to external systems, etc.).
