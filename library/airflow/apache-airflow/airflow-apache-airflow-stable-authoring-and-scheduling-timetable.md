---
title: "Timetables"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Timetables."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable-2.md
---

# Timetables

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timetables.

For a Dag with a time-based schedule (as opposed to event-driven), the Dag’s internal “timetable” drives scheduling. The timetable also determines the data interval and the logical date of each run created for the Dag.

Dags scheduled with a cron expression or timedelta object are internally converted to always use a timetable.

If a cron expression or timedelta is sufficient for your use case, you don’t need to worry about writing a custom timetable because Airflow has default timetables that handle those cases. But for more complicated scheduling requirements, you can create your own timetable class and pass that to the Dag’s schedule argument.

Some examples of when custom timetable implementations are useful:
- Task runs that occur at different times each day. For example, an astronomer might find it useful to run a task at dawn to process data collected from the previous night-time period.
- Schedules that don’t follow the Gregorian calendar. For example, create a run for each month in the [Traditional Chinese Calendar](https://en.wikipedia.org/wiki/Chinese_calendar). This is conceptually similar to the sunrise case, but for a different time scale.
- Rolling windows, or overlapping data intervals. For example, you might want to have a run each day, but make each run cover the period of the previous seven days. It is possible to hack this with a cron expression, but a custom data interval provides a more natural representation.
- Data intervals with “holes” between intervals instead of a contiguous window. Built-in data-interval cron and timedelta timetables always produce contiguous intervals; the default trigger timetables use a zero-width interval at each tick. See [Data Interval](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html#data-interval).

Airflow allows you to write custom timetables in plugins and use them in Dags. You can find an example demonstrating a custom timetable in the [Customizing Dag Scheduling with Timetables](https://airflow.apache.org/docs/apache-airflow/stable/howto/timetable.html) how-to guide.

Note

## Timetables (continued 1)

As a general rule, always access Variables, Connections, or anything else that needs access to the database as late as possible in your code. See [Timetables](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md) for more best practices to follow.

## Built-in Timetables

Airflow comes with several common timetables built-in to cover the most common use cases. Additional timetables may be available in plugins.

## DeltaTriggerTimetable

A timetable that accepts a [datetime.timedelta](by-subject/python/3/python-3-library-datetime.md) or dateutil.relativedelta.relativedelta, and runs the Dag once a delta passes.

See also

Differences between “trigger” and “data interval” timetables

```
from datetime import timedelta

from airflow.timetables.trigger import DeltaTriggerTimetable

@dag(schedule=DeltaTriggerTimetable(timedelta(days=7)), ...)  # Once every week.
def example_dag():
    pass

```

You can also provide a static data interval to the timetable. The optional interval argument also should be a [datetime.timedelta](by-subject/python/3/python-3-library-datetime.md) or dateutil.relativedelta.relativedelta. When using these arguments, a triggered Dag run’s data interval spans the specified duration, and ends with the trigger time.

```
from datetime import UTC, datetime, timedelta

from dateutil.relativedelta import relativedelta, FR

from airflow.timetables.trigger import DeltaTriggerTimetable

@dag(
    # Runs every Friday at 18:00 to cover the work week.
    schedule=DeltaTriggerTimetable(
        relativedelta(weekday=FR(), hour=18),
        interval=timedelta(days=4, hours=9),
    ),
    start_date=datetime(2025, 1, 3, 18, tzinfo=UTC),
    ...,
)
def example_dag():
    pass

```
