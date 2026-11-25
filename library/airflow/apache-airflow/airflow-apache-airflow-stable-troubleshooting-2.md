---
title: "Troubleshooting: Task stuck in running state"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/troubleshooting.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Troubleshooting: Task stuck in running state."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-troubleshooting.md
---

# Troubleshooting

> Source: https://airflow.apache.org/docs/apache-airflow/stable/troubleshooting.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Troubleshooting: Task stuck in running state.

## Task stuck in running state

A task may remain running in the UI even though it appears to make no progress. If the task instance stops sending heartbeats, the scheduler detects a [task instance heartbeat timeout](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) (formerly called a zombie task) and may mark the task as failed or reschedule it.

Here are some of the common causes:
- The worker ran out of memory and was killed. See Out of memory error (OOM).
- The worker stopped running or stopped sending heartbeats, for example after a restart, eviction, scale-down, or liveness probe failure.

How to troubleshoot:
- Check the task logs. If they stop abruptly, inspect worker and infrastructure logs for the same timestamp.
- Check whether the worker is still running and sending heartbeats.
- Check infrastructure logs for OOM kills, restarts, evictions, liveness probe failures, or scale-down events.
- If the worker is healthy but heartbeat timeouts continue to occur, review [scheduler.task_instance_heartbeat_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-task-instance-heartbeat-timeout).

## Process terminated by signal

Sometimes, Airflow or some adjacent system will kill a task instance’s TaskRunner, causing the task instance to fail.

Below we discuss a few common cases.

#### Dag run timeout

A dag run timeout can be specified by dagrun_timeout in the dag’s definition. The task process would likely be killed with SIGTERM (exit code -15).

#### Out of memory error (OOM)

When a task process consumes too much memory for a worker, the best case scenario is it is killed with SIGKILL (exit code -9). Depending on configuration and infrastructure, it is also possible that the whole worker will be killed due to OOM and then the tasks would be marked as failed after failing to heartbeat.

## Lingering task supervisor processes

Under very high concurrency the socket handlers inside the task supervisor may miss the final EOF events from the task process. When this occurs the supervisor believes sockets are still open and will not exit. The [workers.socket_cleanup_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-workers-socket-cleanup-timeout) option controls how long the supervisor waits after the task finishes before force-closing any remaining sockets. If you observe leftover supervisor processes, consider increasing this delay.
