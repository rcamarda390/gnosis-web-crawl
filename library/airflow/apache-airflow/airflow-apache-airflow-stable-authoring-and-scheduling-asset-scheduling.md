---
title: "Asset-Aware Scheduling"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Asset-Aware Scheduling."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling-2.md
---

# Asset-Aware Scheduling

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Asset-Aware Scheduling.

Added in version 2.4.

## Quickstart

In addition to scheduling Dags based on time, you can also schedule Dags to run based on when a task updates an asset.

```
from airflow.sdk import DAG, Asset

with DAG(...):
    MyOperator(
        # this task updates example.csv
        outlets=[Asset("s3://asset-bucket/example.csv")],
        ...,
    )

with DAG(
    # this Dag should be run when example.csv is updated (by dag1)
    schedule=[Asset("s3://asset-bucket/example.csv")],
    ...,
):
    ...

```

See also

[Asset Definitions](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/assets.html#asset-definitions) for how to declare assets.

## Schedule Dags with assets

You can use assets to specify data dependencies in your Dags. The following example shows how after the producer task in the producer Dag successfully completes, Airflow schedules the consumer Dag. Airflow marks an asset as updated only if the task completes successfully. If the task fails or if it is skipped, no update occurs, and Airflow doesn’t schedule the consumer Dag.

```
example_asset = Asset("s3://asset/example.csv")

with DAG(dag_id="producer", ...):
    BashOperator(task_id="producer", outlets=[example_asset], ...)

with DAG(dag_id="consumer", schedule=[example_asset], ...):
    ...

```

You can find a listing of the relationships between assets and Dags in the [Asset Views](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-ui.md).

## Multiple assets

Because the schedule parameter is a list, Dags can require multiple assets. Airflow schedules a Dag after all assets the Dag consumes have been updated at least once since the last time the Dag ran:

```
with DAG(
    dag_id="multiple_assets_example",
    schedule=[
        example_asset_1,
        example_asset_2,
        example_asset_3,
    ],
    ...,
):
    ...

```

If one asset is updated multiple times before all consumed assets update, the downstream Dag still only runs once, as shown in this illustration:

graph asset_event_timeline { graph [layout=neato] { node [margin=0 fontcolor=blue width=0.1 shape=point label=""] e1 [pos="1,2.5!"] e2 [pos="2,2.5!"] e3 [pos="2.5,2!"] e4 [pos="4,2.5!"] e5 [pos="5,2!"] e6 [pos="6,2.5!"] e7 [pos="7,1.5!"] r7 [pos="7,1!" shape=star width=0.25 height=0.25 fixedsize=shape] e8 [pos="8,2!"] e9 [pos="9,1.5!"] e10 [pos="10,2!"] e11 [pos="11,1.5!"] e12 [pos="12,2!"] e13 [pos="13,2.5!"] r13 [pos="13,1!" shape=star width=0.25 height=0.25 fixedsize=shape] } { node [shape=none label="" width=0] end_ds1 [pos="14,2.5!"] end_ds2 [pos="14,2!"] end_ds3 [pos="14,1.5!"] } { node [shape=none margin=0.25 fontname="roboto,sans-serif"] example_asset_1 [ pos="-0.5,2.5!"] example_asset_2 [ pos="-0.5,2!"] example_asset_3 [ pos="-0.5,1.5!"] dag_runs [label="DagRuns created" pos="-0.5,1!"] } edge [color=lightgrey] example_asset_1 -- e1 -- e2 -- e4 -- e6 -- e13 -- end_ds1 example_asset_2 -- e3 -- e5 -- e8 -- e10 -- e12 -- end_ds2 example_asset_3 -- e7 -- e9 -- e11 -- end_ds3 }

## Gate scheduled runs on asset updates

Use AssetAndTimeSchedule when you want a Dag to follow a normal time-based timetable but only create a scheduled DagRun after specific assets have been updated. Airflow creates the scheduled DagRun only when both the timetable’s scheduled time has arrived and every required asset has queued an event. When the DagRun is created, those asset events are consumed so the next scheduled run waits for new updates. This does not create additional asset-triggered runs.

If the scheduled time arrives before the required assets are ready, Airflow does not create a DagRun. The scheduler re-checks on later loops and holds the oldest pending scheduled slot until the assets arrive.

```
from airflow.sdk import DAG, Asset, AssetAndTimeSchedule, CronTriggerTimetable

example_asset = Asset("s3://asset/example.csv")

with DAG(
    dag_id="gated_hourly_dag",
    schedule=AssetAndTimeSchedule(
        timetable=CronTriggerTimetable("0 * * * *", timezone="UTC"),
        assets=[example_asset],
    ),
    ...,
):
    ...

```
