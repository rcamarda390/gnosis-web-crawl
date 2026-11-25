---
title: "Tasks"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Tasks."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-2.md
---

# Tasks

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tasks.

A Task is the basic unit of execution in Airflow. Tasks are arranged into [Dags](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md), and then have upstream and downstream dependencies set between them in order to express the order they should run in.

There are three basic kinds of Task:
- [Operators](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators.md), predefined task templates that you can string together quickly to build most parts of your Dags.
- [Sensors](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/sensors.html), a special subclass of Operators which are entirely about waiting for an external event to happen.
- A [TaskFlow](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-taskflow.md)-decorated @task, which is a custom Python function packaged up as a Task.

Internally, these are all actually subclasses of Airflow’s BaseOperator, and the concepts of Task and Operator are somewhat interchangeable, but it’s useful to think of them as separate concepts - essentially, Operators and Sensors are templates, and when you call one in a Dag file, you’re making a Task.

## Relationships

The key part of using Tasks is defining how they relate to each other - their dependencies, or as we say in Airflow, their upstream and downstream tasks. You declare your Tasks first, and then you declare their dependencies second.

Note

We call the upstream task the one that is directly preceding the other task. We used to call it a parent task before. Be aware that this concept does not describe the tasks that are higher in the tasks hierarchy (i.e. they are not a direct parents of the task). Same definition applies to downstream task, which needs to be a direct child of the other task.

There are two ways of declaring dependencies - using the >> and << (bitshift) operators:

```
first_task >> second_task >> [third_task, fourth_task]

```

Or the more explicit set_upstream and set_downstream methods:

```
first_task.set_downstream(second_task)
third_task.set_upstream(second_task)

```

These both do exactly the same thing, but in general we recommend you use the bitshift operators, as they are easier to read in most cases.

By default, a Task will run when all of its upstream (parent) tasks have succeeded, but there are many ways of modifying this behaviour to add branching, to only wait for some upstream tasks, or to change behaviour based on where the current run is in history. For more, see [Control Flow](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md).

Tasks don’t pass information to each other by default, and run entirely independently. If you want to pass information from one Task to another, you should use [XComs](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-xcoms.md).
