---
title: "Dags: Running Dags"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags: Running Dags."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-4.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags: Running Dags.

## Running Dags

Dags will run in one of two ways:

- When they are triggered either manually or via the API
- On a defined schedule, which is defined as part of the Dag

Dags do not require a schedule, but it’s very common to define one. You define it via the schedule argument, like this:

```
with DAG("my_daily_dag", schedule="@daily"):
    ...

```

There are various valid values for the schedule argument:

```
with DAG("my_daily_dag", schedule="0 0 * * *"):
    ...

with DAG("my_one_time_dag", schedule="@once"):
    ...

with DAG("my_continuous_dag", schedule="@continuous"):
    ...

```

Tip

For more information different types of scheduling, see [Authoring and Scheduling](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling.md).

Every time you run a Dag, you are creating a new instance of that Dag which Airflow calls a [Dag Run](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html). Dag Runs can run in parallel for the same Dag, and each has a defined data interval, which identifies the period of data the tasks should operate on.

As an example of why this is useful, consider writing a Dag that processes a daily set of experimental data. It’s been rewritten, and you want to run it on the previous 3 months of data—no problem, since Airflow can backfill the Dag and run copies of it for every day in those previous 3 months, all at once.

Those Dag Runs will all have been started on the same actual day, but each Dag Run will have one data interval covering a single day in that 3 month period, and that data interval is all the tasks, operators and sensors inside the Dag look at when they run.

In much the same way a Dag instantiates into a Dag Run every time it’s run, Tasks specified inside a Dag are also instantiated into [Task Instances](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) along with it.

## Running Dags (cont. 1)

A Dag run will have a start date when it starts, and end date when it ends. This period describes the time when the Dag actually ‘ran.’ Aside from the Dag run’s start and end date, there is another date called logical date (formally known as execution date), which describes the intended time a Dag run is scheduled or triggered. The reason why this is called logical is because of the abstract nature of it having multiple meanings, depending on the context of the Dag run itself.

For example, if a Dag run is manually triggered by the user, its logical date would be the date and time of which the Dag run was triggered, and the value should be equal to Dag run’s start date. However, when the Dag is being automatically scheduled, with certain schedule interval put in place, the logical date is going to indicate the time at which it marks the start of the data interval, where the Dag run’s start date would then be the logical date + scheduled interval.

Tip

For more information on logical date, see [Data Interval](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html#data-interval) and [What does execution_date mean?](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq.md).

## Dag Assignment

Note that every single Operator/Task must be assigned to a Dag in order to run. Airflow has several ways of calculating the Dag without you passing it explicitly:
- If you declare your Operator inside a with DAG block
- If you declare your Operator inside a @dag decorator
- If you put your Operator upstream or downstream of an Operator that has a Dag

Otherwise, you must pass it into each Operator with dag=.

## Default Arguments

Often, many Operators inside a Dag need the same set of default arguments (such as their retries). Rather than having to specify this individually for every Operator, you can instead pass default_args to the Dag when you create it, and it will auto-apply them to any operator tied to it:

```
import pendulum

with DAG(
    dag_id="my_dag",
    start_date=pendulum.datetime(2016, 1, 1),
    schedule="@daily",
    default_args={"retries": 2},
):
    op = BashOperator(task_id="hello_world", bash_command="Hello World!")
    print(op.retries)  # 2

```
