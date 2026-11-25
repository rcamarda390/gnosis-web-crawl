---
title: "Timetables: EventsTimetable"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Timetables: EventsTimetable."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable-4.md
---

# Timetables

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Timetables: EventsTimetable.

## EventsTimetable

Pass a list of datetimes for the Dag to run after. This can be useful for timing based on sporting events, planned communication campaigns, and other schedules that are arbitrary and irregular, but predictable.

The list of events must be finite and of reasonable size as it must be loaded every time the Dag is parsed. Optionally, use the restrict_to_events flag to force manual runs of the Dag that use the time of the most recent, or very first, event for the data interval. Otherwise, manual runs begin with a data_interval_start and data_interval_end equal to the time at which the manual run started. You can also name the set of events using the description parameter, which will be displayed in the Airflow UI.

```
from airflow.timetables.events import EventsTimetable

@dag(
    schedule=EventsTimetable(
        event_dates=[
            pendulum.datetime(2022, 4, 5, 8, 27, tz="America/Chicago"),
            pendulum.datetime(2022, 4, 17, 8, 27, tz="America/Chicago"),
            pendulum.datetime(2022, 4, 22, 20, 50, tz="America/Chicago"),
        ],
        description="My Team's Baseball Games",
        restrict_to_events=False,
    ),
    ...,
)
def example_dag():
    pass

```

## AssetOrTimeSchedule

Combining conditional asset expressions with time-based schedules enhances scheduling flexibility.

Asset-aware timetables let you combine a time-based schedule with an asset expression:
- AssetOrTimeSchedule schedules Dag runs both on the timetable and whenever the assets update. It creates traditional scheduled runs and asset-triggered runs independently.
- AssetAndTimeSchedule keeps the Dag on a time-based timetable but only creates a scheduled run after all referenced assets are ready. When the run is created, the asset events are consumed so the next scheduled run waits for the next set of updates. No asset-triggered runs are created.

This feature is particularly useful in scenarios where a Dag needs to run on asset updates and also at periodic intervals. It ensures that the workflow remains responsive to data changes and consistently runs regular checks or updates.

Here’s an example of a Dag using AssetOrTimeSchedule:

```
from airflow.sdk import AssetOrTimeSchedule, CronTriggerTimetable

@dag(
    schedule=AssetOrTimeSchedule(
        timetable=CronTriggerTimetable("0 1 * * 3", timezone="UTC"), assets=(dag1_asset & dag2_asset)
    ),
    ...,
)
def example_dag():
    pass

```

Here’s an example of a Dag using AssetAndTimeSchedule to require both the time-based schedule and fresh assets before a run is created:

```
from airflow.sdk import AssetAndTimeSchedule, CronTriggerTimetable

@dag(
    schedule=AssetAndTimeSchedule(
        timetable=CronTriggerTimetable("0 1 * * 3", timezone="UTC"),
        assets=(dag1_asset & dag2_asset),
    ),
)
def example_gated_dag():
    # Dag tasks go here
    pass

```
