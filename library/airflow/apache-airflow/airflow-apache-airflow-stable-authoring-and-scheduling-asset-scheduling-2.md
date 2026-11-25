---
title: "Asset-Aware Scheduling: Fetching information from a triggering asset event"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Asset-Aware Scheduling: Fetching information from a triggering asset event."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling-3.md
---

# Asset-Aware Scheduling

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Asset-Aware Scheduling: Fetching information from a triggering asset event.

## Fetching information from a triggering asset event

A triggered Dag can fetch information from the asset that triggered it using the triggering_asset_events template or parameter. See more at [Templates reference](https://airflow.apache.org/docs/apache-airflow/stable/templates-ref.html#templates-ref).

The triggering_asset_events is a dictionary that looks like this:

```
{
    Asset("s3://asset-bucket/example.csv"): [
        AssetEvent(uri="s3://asset-bucket/example.csv", source_dag_run=DagRun(...), ...),
        ...,
    ],
    Asset("s3://another-bucket/another.csv"): [
        AssetEvent(uri="s3://another-bucket/another.csv", source_dag_run=DagRun(...), ...),
        ...,
    ],
}

```

You can access this information in your tasks using Jinja templating or directly in Python functions.

## Accessing triggering asset events with Jinja

Note

In Airflow 3.1.x, the source_dag_run attribute of AssetEvent is not exposed to Jinja templates, and attempting to access it will result in a template rendering error.

Added in version 3.2.0.

You can use Jinja templating to pass information from the triggering asset events to your operators.

Example: Single Triggering Asset

If your DAG is triggered by a single asset, you can access its information like this:

```
example_snowflake_asset = Asset("snowflake://my_db/my_schema/my_table")

with DAG(dag_id="query_snowflake_data", schedule=[example_snowflake_asset], ...):
    SQLExecuteQueryOperator(
        task_id="query",
        conn_id="snowflake_default",
        sql="""
          SELECT *
          FROM my_db.my_schema.my_table
          WHERE "updated_at" >= '{{ (triggering_asset_events.values() | first | first).source_dag_run.data_interval_start }}'
          AND "updated_at" < '{{ (triggering_asset_events.values() | first | first).source_dag_run.data_interval_end }}';
        """,
    )

```

In this example, triggering_asset_events.values() | first | first does the following: 1. triggering_asset_events.values(): Gets a list of all lists of asset events. 2. | first: Gets the first list of asset events (since we only have one triggering asset). 3. | first: Gets the first AssetEvent from that list.

Example: Multiple Triggering Assets

When your DAG is triggered by multiple assets, you can iterate through them in your Jinja template.

## Accessing triggering asset events with Jinja (cont. 1)

```
with DAG(dag_id="process_assets", schedule=[asset1, asset2], ...):
    BashOperator(
        task_id="process",
        bash_command="""
        {% for asset_uri, events in triggering_asset_events.items() %}
          echo "Processing asset: {{ asset_uri }}"
          {% for event in events %}
            echo "  Triggered by DAG: {{ event.source_dag_run.dag_id }}"
            echo "  Data interval start: {{ event.source_dag_run.data_interval_start }}"
            echo "  Data interval end: {{ event.source_dag_run.data_interval_end }}"
          {% endfor %}
        {% endfor %}
        """,
    )

```
