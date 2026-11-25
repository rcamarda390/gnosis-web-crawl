---
title: "Asset-Aware Scheduling: Accessing triggering asset events in Python"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Asset-Aware Scheduling: Accessing triggering asset events in Python."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling-4.md
---

# Asset-Aware Scheduling

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Asset-Aware Scheduling: Accessing triggering asset events in Python.

## Accessing triggering asset events in Python

You can also access the triggering_asset_events directly in a Python function by passing it as a parameter.

```
@task
def print_triggering_asset_events(triggering_asset_events=None):
    if triggering_asset_events:
        for asset, asset_events in triggering_asset_events.items():
            print(f"Asset: {asset.uri}")
            for event in asset_events:
                print(f"  - Triggered by DAG run: {event.source_dag_run.dag_id}")
                print(
                    f"    Data interval: {event.source_dag_run.data_interval_start} to {event.source_dag_run.data_interval_end}"
                )
                print(f"    Run ID: {event.source_dag_run.run_id}")
                print(f"    Timestamp: {event.timestamp}")

print_triggering_asset_events()

```

Note

When a DAG is scheduled by multiple assets, there may be multiple asset events for each asset. The logic for handling these events can be complex. It is up to the DAG author to decide how to process them. For example, you might want to process all new data since the last run, or you might want to process each triggering event individually.

Note that this example is using [(.values() | first | first)](https://jinja.palletsprojects.com/en/3.1.x/templates/#jinja-filters.first) to fetch the first of one asset given to the Dag, and the first of one AssetEvent for that asset. An implementation can be quite complex if you have multiple assets, potentially with multiple AssetEvents.

## Event-driven scheduling

Asset-based scheduling triggered by other Dags (internal event-driven scheduling) does not cover all use cases. Often you also need to trigger Dags from external events such as system signals, messages, or real-time data changes. Airflow supports two main approaches for external event-driven scheduling:

## Push-based scheduling (REST API)

Added in version 2.9.

External systems can push asset events into Airflow using the REST API. For example, the Dag waiting_for_asset_1_and_2 will be triggered when tasks update both assets “asset-1” and “asset-2”. Once “asset-1” is updated, Airflow creates a record. This ensures that Airflow knows to trigger the Dag when “asset-2” is updated. These records are called queued asset events.

```
with DAG(
    dag_id="waiting_for_asset_1_and_2",
    schedule=[Asset("asset-1"), Asset("asset-2")],
    ...,
):
    ...

```

queuedEvent API endpoints are available to manipulate these records:
- Get a queued asset event for a Dag: /assets/queuedEvent/{uri}
- Get queued asset events for a Dag: /dags/{dag_id}/assets/queuedEvent
- Delete a queued asset event for a Dag: /assets/queuedEvent/{uri}
- Delete queued asset events for a Dag: /dags/{dag_id}/assets/queuedEvent
- Get queued asset events for an asset: /dags/{dag_id}/assets/queuedEvent/{uri}
- Delete queued asset events for an asset: DELETE /dags/{dag_id}/assets/queuedEvent/{uri}

For details on usage and parameters, see [Airflow API](https://airflow.apache.org/docs/apache-airflow/stable/stable-rest-api-ref.html).

## Pull-based scheduling (Asset Watchers)

Instead of relying on external systems to push events, Airflow can pull from external event sources directly. This is done using AssetWatcher classes and triggers compatible with event-driven scheduling.
- An AssetWatcher monitors an external source such as a queue or storage system.
- When a relevant event occurs, it updates the corresponding asset and triggers Dag execution.
- Only triggers that inherit from BaseEventTrigger are compatible, to avoid infinite rescheduling scenarios.

For more details and examples, see [Event-driven scheduling](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/event-scheduling.html).
