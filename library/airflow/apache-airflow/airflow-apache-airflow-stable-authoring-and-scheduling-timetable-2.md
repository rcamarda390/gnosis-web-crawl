---
title: "Timetables: CronTriggerTimetable"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Timetables: CronTriggerTimetable."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable-3.md
---

# Timetables

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timetables: CronTriggerTimetable.

## CronTriggerTimetable

A timetable that accepts a cron expression, and triggers Dag runs according to it.

See also

Differences between “trigger” and “data interval” timetables

```
from airflow.timetables.trigger import CronTriggerTimetable

@dag(schedule=CronTriggerTimetable("0 1 * * 3", timezone="UTC"), ...)  # At 01:00 on Wednesday
def example_dag():
    pass

```

You can also provide a static data interval to the timetable. The optional interval argument must be a [datetime.timedelta](by-subject/python/3/python-3-library-datetime.md) or dateutil.relativedelta.relativedelta. When using these arguments, a triggered Dag run’s data interval spans the specified duration, and ends with the trigger time.

```
from datetime import timedelta

from airflow.timetables.trigger import CronTriggerTimetable

@dag(
    # Runs every Friday at 18:00 to cover the work week (9:00 Monday to 18:00 Friday).
    schedule=CronTriggerTimetable(
        "0 18 * * 5",
        timezone="UTC",
        interval=timedelta(days=4, hours=9),
    ),
    ...,
)
def example_dag():
    pass

```

## MultipleCronTriggerTimetable

This is similar to CronTriggerTimetable except it takes multiple cron expressions. A Dag run is scheduled whenever any of the expressions matches the time. It is particularly useful when the desired schedule cannot be expressed by one single cron expression.

```
from airflow.timetables.trigger import MultipleCronTriggerTimetable

# At 1:10 and 2:40 each day.
@dag(schedule=MultipleCronTriggerTimetable("10 1 * * *", "40 2 * * *", timezone="UTC"), ...)
def example_dag():
    pass

```

The same optional interval argument as CronTriggerTimetable is also available.

```
from datetime import timedelta

from airflow.timetables.trigger import MultipleCronTriggerTimetable

@dag(
    schedule=MultipleCronTriggerTimetable(
        "10 1 * * *",
        "40 2 * * *",
        timezone="UTC",
        interval=timedelta(hours=1),
    ),
    ...,
)
def example_dag():
    pass

```

## DeltaDataIntervalTimetable

A timetable that schedules data intervals with a time delta. You can select it by providing a DeltaDataIntervalTimetable to the schedule parameter of a Dag.

This timetable focuses on the data interval value and does not necessarily align execution dates with arbitrary bounds, such as the start of day or of hour.

See also

Differences between the cron and delta data interval timetables

```
from datetime import timedelta

from airflow.sdk import dag, DeltaDataIntervalTimetable

@dag(schedule=DeltaDataIntervalTimetable(timedelta(minutes=30)))
def example_dag():
    pass

```

## CronDataIntervalTimetable

A timetable that accepts a cron expression, creates data intervals according to the interval between each cron trigger points, and triggers a Dag run at the end of each data interval. You can select it by providing a CronDataIntervalTimetable to the schedule parameter of a Dag.

See also

Differences between “trigger” and “data interval” timetables

See also

Differences between the cron and delta data interval timetables

```
from airflow.sdk import dag, CronDataIntervalTimetable

@dag(schedule=CronDataIntervalTimetable("0 1 * * 3"))  # At 01:00 on Wednesday.
def example_dag():
    pass

```
