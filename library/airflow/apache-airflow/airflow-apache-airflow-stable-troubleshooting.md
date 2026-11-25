---
title: "Troubleshooting"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/troubleshooting.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Troubleshooting."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-troubleshooting-2.md
---

# Troubleshooting

> Source: https://airflow.apache.org/docs/apache-airflow/stable/troubleshooting.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting.

## Task state changed externally

This message indicates that the task instance’s state does not match the state reported by another component. The message itself does not identify the root cause.

#### What this message means

Task state can be updated by different Airflow components or by external actions. If the state reported by the executor does not match the state stored for the task instance, Airflow may log a state mismatch.

One common message looks like this:

```
Executor <executor> reported that the task instance <ti> finished with state <executor_state>, but the task instance's state attribute is <ti_state>.

```

Check the logs around the time of the state change to determine what caused it.

#### How to investigate

Start with the task and scheduler logs, then check the worker or infrastructure logs if the cause is not clear.
1. Check task logs. If there are no logs in the UI, the task likely never started on a worker, or the worker died before it could write logs.
1. Check scheduler logs around the same timestamp.
1. Check worker or executor logs, to see whether the task was received, started, or never dispatched.
1. Check infrastructure logs (container, pod, or host) for OOM, eviction, or restarts. See Process terminated by signal for SIGTERM and SIGKILL.
1. Check whether a user or an external process changed the task state in the Airflow UI or through the [Airflow REST API](https://airflow.apache.org/docs/apache-airflow/stable/stable-rest-api-ref.html).

#### Common causes

## Task state changed externally (cont. 1)

Below are some example scenarios where a task’s state may be changed by a component other than the executor:
- If a task’s Dag failed to parse on the worker, the scheduler may mark the task as failed. If confirmed, consider increasing [core.dagbag_import_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-dagbag-import-timeout) and [dag_processor.dag_file_processor_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-dag-processor-dag-file-processor-timeout).
- A task can be retried or marked as failed if it remains queued longer than [scheduler.task_queued_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-task-queued-timeout). See Task stuck in queued state.
- If a [task instance’s heartbeat times out](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md), it will be marked failed by the scheduler. See Task stuck in running state.
- The task process was killed by the operating system or orchestrator. See Process terminated by signal.
- A user or an external process marked the task as successful or failed in the Airflow UI or through the [Airflow REST API](https://airflow.apache.org/docs/apache-airflow/stable/stable-rest-api-ref.html).

## Task stuck in queued state

A task remains queued while it is waiting to be executed. If it stays queued longer than [scheduler.task_queued_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-task-queued-timeout) (default 600 seconds), it may be retried or marked as failed. There will often be no task logs in the UI, because a worker never ran the task.

Here are some of the common causes:
- Not enough worker capacity.
- The executor is unable to dispatch tasks to workers.
- The queued timeout is shorter than how long tasks wait under normal load.

How to troubleshoot:
- Check scheduler logs for tasks stuck in queued.
- Confirm workers are running and accepting work.
- If tasks wait in queue longer than the timeout under normal load, increase [scheduler.task_queued_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-task-queued-timeout) or add worker capacity.
