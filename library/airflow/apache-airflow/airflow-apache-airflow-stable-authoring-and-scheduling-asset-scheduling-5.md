---
title: "Asset-Aware Scheduling: Combining asset and time-based schedules"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Asset-Aware Scheduling: Combining asset and time-based schedules."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling-4.md
---

# Asset-Aware Scheduling

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Asset-Aware Scheduling: Combining asset and time-based schedules.

## Combining asset and time-based schedules

### AssetTimetable Integration

Asset-aware timetables combine asset expressions with a time-based schedule:
- Use AssetOrTimeSchedule to create runs both on a timetable and when assets update, producing scheduled runs and asset-triggered runs independently.
- Use AssetAndTimeSchedule to keep a Dag on a timetable but only create scheduled runs once the referenced assets have been updated.

For more detailed information on asset-aware timetables, refer to [AssetOrTimeSchedule](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-timetable.md).

## Controlling DagRun creation per asset event

Added in version 3.4.0.

Asset-triggered Dags create one Dag run per event by default. Set batch_asset_events=True on the timetable to consume queued events together in one run. The [batch_asset_events](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-batch-asset-events) setting changes the default for the deployment; an explicit timetable argument takes precedence. Reparse Dags after changing the setting. Previously serialized timetables without this option retain batching until they are reparsed.

The option is also available on AssetOrTimeSchedule and PartitionedAssetTimetable. Asset conditions using & and partition mappers based on RollupMapper need several events to satisfy their condition and cannot consume each event independently, so they default to batching when batch_asset_events is not set. Passing batch_asset_events=False explicitly for them makes timetable validation raise an error. Single-asset schedules and | expressions support either mode.

Pending partitioned runs created while batching was disabled are not merged when you enable batching, so let them finish before changing the setting.

For non-partitioned Dags, per-event run creation respects max_active_runs and the scheduler’s [max_dagruns_to_create_per_loop](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-max-dagruns-to-create-per-loop) budget. Events left over remain queued for subsequent scheduler passes.

For non-partitioned asset-triggered Dags, catchup=False consumes only events queued for that Dag. It does not discard a queued backlog: with batching disabled, each queued event still produces its own run.

## Controlling DagRun creation per asset event (cont. 1)

With catchup=True, once queued events satisfy the asset condition, the scheduler also includes older, unconsumed events for the Dag’s scheduled assets and aliases, including events emitted before the Dag started consuming them. Events already consumed by a run of that Dag are excluded in both modes. batch_asset_events controls whether the eligible events produce separate runs or are consumed together.

```
from airflow.sdk import DAG, Asset, AssetTriggeredTimetable

# Each update to "data-file" produces its own DagRun
with DAG(
    dag_id="per-event-consumer",
    schedule=AssetTriggeredTimetable(
        assets=Asset("s3://bucket/data-file"),
        batch_asset_events=False,
    ),
):
    ...

```

To consume several queued updates to an asset in one run, enable batching:

```
with DAG(
    dag_id="combined-consumer",
    schedule=AssetTriggeredTimetable(
        assets=Asset("s3://bucket/orders"),
        batch_asset_events=True,
    ),
):
    ...

```
