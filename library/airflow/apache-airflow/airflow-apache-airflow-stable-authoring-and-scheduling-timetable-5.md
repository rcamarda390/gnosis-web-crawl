---
title: "Timetables: Differences between “trigger” and “data interval” timetables (cont. 2)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Timetables: Differences between “trigger” and “data interval” timetables (cont. 2)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable-4.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable-6.md
---

# Timetables

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timetables: Differences between “trigger” and “data interval” timetables (cont. 2).

## Differences between “trigger” and “data interval” timetables (cont. 2)

Both trigger and data interval timetables can create the first Dag run immediately when catchup=False and start_date is in the past. What differs is which run is selected and how logical_date / run_id are derived. Without a start_date (optional when catchup=False), a trigger timetable with the default run_immediately=False waits for the next future tick instead — midnight on February 1st in the example below.

logical_date is always data_interval_start. The timestamp embedded in run_id comes from run_after (when the run is eligible to start). For a zero-width trigger timetable those coincide; for a data-interval timetable run_after is data_interval_end, so the run_id timestamp is one period after logical_date.

For example, suppose there is a cron expression @daily or 0 0 * * *, a past start_date, and catchup=False. If you enable the Dag at 3PM on January 31st,
- CronTriggerTimetable immediately creates a Dag run for the most recent tick — midnight on January 31st. logical_date, data_interval_start, data_interval_end, and the run_id timestamp are all that midnight.
- CronDataIntervalTimetable immediately creates a Dag run for the most recently completed interval (midnight January 30 through midnight January 31st). logical_date / data_interval_start are January 30; run_after and the run_id timestamp are midnight on January 31st.

The following is another example showing the difference when skipping Dag runs:

## Differences between “trigger” and “data interval” timetables (cont. 3)

Suppose there are two running Dags with a cron expression @daily or 0 0 * * * that use the two different timetables. If you pause the Dags at 3PM on January 31st and re-enable them at 3PM on February 2nd (still with catchup=False),
- CronTriggerTimetable skips the missed tick on February 1st. It immediately creates a Dag run for midnight on February 2nd (the most recent applicable tick). The next future tick is midnight on February 3rd.
- CronDataIntervalTimetable skips the completed interval that would have ended at midnight on February 1st (January 31st through February 1st). It immediately creates a Dag run for the most recently completed interval (February 1st through February 2nd). The still-open interval ending at the next midnight is not created yet.

In these examples, a trigger timetable creates Dag runs at schedule ticks people typically expect for a workflow clock, while a data-interval timetable is designed around the contiguous data window each run processes.

#### Switching between trigger and data interval timetables on an existing Dag

The two kinds of timetable can disagree on logical_date for the same schedule tick: a zero-width trigger run uses the trigger time, while a data-interval run uses data_interval_start. Switching a Dag from a trigger timetable to a data-interval timetable when it already has existing dagruns will skip one scheduled run, because the next run is advanced one period to avoid colliding with the previous run’s logical_date. The reverse direction (data interval -> trigger) does not skip a run.

This transition can happen without editing a Dag, in two ways:
- Flipping [scheduler] create_cron_data_intervals changes how every Dag with a bare cron string in schedule= resolves its timetable.
- Crossing a version boundary where the default differs. Airflow 3 defaults to False; Airflow 2.x defaults to True.

## Differences between “trigger” and “data interval” timetables (cont. 4)

To keep logical_date semantics stable across either change, decide which timetable you want and pin it before the change: set the flag explicitly to the same value on both sides, or convert affected Dags to use an explicit timetable instance in schedule= so the flag no longer applies.
