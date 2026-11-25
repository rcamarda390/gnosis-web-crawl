---
title: "Timetables: Differences between “trigger” and “data interval” timetables"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Timetables: Differences between “trigger” and “data interval” timetables."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable-5.md
---

# Timetables

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timetables: Differences between “trigger” and “data interval” timetables.

## Differences between “trigger” and “data interval” timetables

Airflow has two sets of timetables for cron and delta schedules:
- CronTriggerTimetable and CronDataIntervalTimetable both accept a cron expression.
- DeltaTriggerTimetable and DeltaDataIntervalTimetable both accept a timedelta or relativedelta.

In Airflow 3, a bare cron string such as @daily in schedule= resolves to CronTriggerTimetable by default ([scheduler] create_cron_data_intervals is False). A bare timedelta resolves to DeltaTriggerTimetable by default ([scheduler] create_delta_data_intervals is also False). Pass an explicit data-interval timetable class, or set create_cron_data_intervals to True, to get contiguous windows instead.

Note

[scheduler] create_delta_data_intervals is intended to control timedelta schedules independently, but is not currently consulted. Those schedules follow create_cron_data_intervals as well, so setting only create_delta_data_intervals=True still yields DeltaTriggerTimetable.
- A trigger timetable (CronTriggerTimetable or DeltaTriggerTimetable) represents each run as a point in time: by default data_interval_start and data_interval_end are the same (the trigger time). You can optionally pass a non-zero interval= so the data interval ends at the trigger time and spans that duration. A data-interval timetable (CronDataIntervalTimetable or DeltaDataIntervalTimetable) always uses a contiguous non-zero window between consecutive schedule boundaries.
- logical_date and the timestamp used in run_id differ between the two kinds based on how they handle the data interval, as described in The time when a Dag run is triggered.

#### Data Interval Shape

## Differences between “trigger” and “data interval” timetables (cont. 1)

A trigger timetable uses a point (zero-width) data interval by default. This means that the values of data_interval_start and data_interval_end are the same, the time when a Dag run is triggered. Passing a non-zero interval= makes the interval end at the trigger time and begin interval earlier.

For a data interval timetable, the values of data_interval_start and data_interval_end are different. data_interval_end is the time when a Dag run is triggered (run_after), while data_interval_start is the start of the contiguous window. logical_date is data_interval_start for both kinds.

#### Catchup behavior

By default, catchup is False (Airflow config [scheduler] catchup_by_default). Missed scheduled run times between start_date and “now” are not backfilled when a Dag is activated or re-enabled. The timetable instead selects the most recently applicable scheduled run time:
- For CronTriggerTimetable, the latest cron tick that is not after “now” and not before start_date. For DeltaTriggerTimetable, pickup time itself — a delta has no wall-clock tick to snap to.
- For a data-interval timetable, the most recently completed interval whose end is not after “now”.

If you set catchup=True, the scheduler creates Dag runs from the latest automated run (or start_date if none) forward to “now”, one scheduled run time (or completed interval) at a time in chronological order. Those runs may execute concurrently up to the Dag’s max_active_runs (defaulted from [max_active_runs_per_dag](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-max-active-runs-per-dag)).

Catchup also applies when you pause a Dag for a period and then re-enable it.

See [Catchup](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html#dag-catchup) for a worked example with @daily.

#### The time when a Dag run is triggered
