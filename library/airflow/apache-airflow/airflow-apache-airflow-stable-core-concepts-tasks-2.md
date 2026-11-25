---
title: "Tasks: Task Instances"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Tasks: Task Instances."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-3.md
---

# Tasks

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tasks: Task Instances.

## Task Instances

Much in the same way that a Dag is instantiated into a [Dag Run](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md) each time it runs, the tasks under a Dag are instantiated into Task Instances.

An instance of a Task is a specific run of that task for a given Dag (and thus for a given data interval). They are also the representation of a Task that has state, representing what stage of the lifecycle it is in.

The possible states for a Task Instance are:
- none: The Task has not yet been queued for execution (its dependencies are not yet met)
- scheduled: The scheduler has determined the Task’s dependencies are met and it should run
- queued: The task has been assigned to an Executor and is awaiting a worker
- running: The task is running on a worker (or on a local/synchronous executor)
- success: The task finished running without errors
- restarting: The task was externally requested to restart when it was running
- failed: The task had an error during execution and failed to run
- skipped: The task was skipped due to branching, LatestOnly, or similar, or was marked as skipped manually.
- upstream_failed: An upstream task failed and the [Trigger Rule](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md) says we needed it
- up_for_retry: The task failed, but has retry attempts left and will be rescheduled.
- up_for_reschedule: The task is a [Sensor](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/sensors.html) in reschedule mode, or its retry policy rescheduled it, and will run again later
- deferred: The task has been [deferred to a trigger](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/deferring.html)
- awaiting_input: The task is a [Human-in-the-loop](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/hitl.html) task waiting for a human response. It is managed by the scheduler and uses neither a worker slot nor the triggerer.
- removed: The task has vanished from the Dag since the run started

Ideally, a task should flow from none, to scheduled, to queued, to running, and finally to success.

## Marking a Task Instance as skipped

From the UI, an operator can mark a Task Instance as skipped to record that it was intentionally not run for a Dag Run, for example during incident recovery when an input it waits for is known to never arrive. Unlike marking it as success, this does not suggest the task’s work was done.

Keep the following in mind:
- Only Task Instances that have not started running can be marked as skipped: those with no state, or in the scheduled, up_for_retry or up_for_reschedule state.
- Only the selected Task Instance is affected; upstream, downstream, past and future Task Instances are not changed.
- Marking a task as skipped does not bypass the Dag’s dependencies. Downstream tasks are still evaluated according to their [trigger rules](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md). With the default all_success rule, the skip cascades and downstream tasks are skipped as well. For downstream tasks to still run, they need a trigger rule that tolerates skipped upstream tasks, such as none_failed or none_failed_min_one_success.

When any custom Task (Operator) is running, it will get a copy of the task instance passed to it; as well as being able to inspect task metadata, it also contains methods for things like [XComs](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-xcoms.md).

## Relationship Terminology

For any given Task Instance, there are two types of relationships it has with other instances.

Firstly, it can have upstream and downstream tasks:

```
task1 >> task2 >> task3

```

When a Dag runs, it will create instances for each of these tasks that are upstream/downstream of each other, but which all have the same data interval.

There may also be instances of the same task, but for different data intervals - from other runs of the same Dag. We call these previous and next - it is a different relationship to upstream and downstream!

Note

Some older Airflow documentation may still use “previous” to mean “upstream”. If you find an occurrence of this, please help us fix it!
