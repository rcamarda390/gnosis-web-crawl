---
title: "Asset-Aware Scheduling: Advanced asset scheduling with conditional expressions"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Asset-Aware Scheduling: Advanced asset scheduling with conditional expressions."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-authoring-and-scheduling-asset-scheduling-5.md
---

# Asset-Aware Scheduling

> Source: https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/asset-scheduling.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Asset-Aware Scheduling: Advanced asset scheduling with conditional expressions.

## Advanced asset scheduling with conditional expressions

Apache Airflow includes advanced scheduling capabilities that use conditional expressions with assets. This feature allows you to define complex dependencies for Dag executions based on asset updates, using logical operators for more control on workflow triggers.

### Logical operators for assets

Airflow supports two logical operators for combining asset conditions:
- AND (&): Specifies that the Dag should be triggered only after all of the specified assets have been updated.
- OR (|): Specifies that the Dag should be triggered when any of the specified assets is updated.

These operators enable you to configure your Airflow workflows to use more complex asset update conditions, making them more dynamic and flexible.

## Example Use

Scheduling based on multiple asset updates

To schedule a Dag to run only when two specific assets have both been updated, use the AND operator (&):

```
dag1_asset = Asset("s3://dag1/output_1.txt")
dag2_asset = Asset("s3://dag2/output_1.txt")

with DAG(
    # Consume asset 1 and 2 with asset expressions
    schedule=(dag1_asset & dag2_asset),
    ...,
):
    ...

```

Scheduling based on any asset update

To trigger a Dag execution when either one of two assets is updated, apply the OR operator (|):

```
with DAG(
    # Consume asset 1 or 2 with asset expressions
    schedule=(dag1_asset | dag2_asset),
    ...,
):
    ...

```

Complex Conditional Logic

For scenarios requiring more intricate conditions, such as triggering a Dag when one asset is updated or when both of two other assets are updated, combine the OR and AND operators:

```
dag3_asset = Asset("s3://dag3/output_3.txt")

with DAG(
    # Consume asset 1 or both 2 and 3 with asset expressions
    schedule=(dag1_asset | (dag2_asset & dag3_asset)),
    ...,
):
    ...

```

## Scheduling based on asset aliases

Since asset events added to an alias are just simple asset events, a downstream Dag depending on the actual asset can read asset events of it normally, without considering the associated aliases. A downstream Dag can also depend on an asset alias. The authoring syntax is referencing the AssetAlias by name, and the associated asset events are picked up for scheduling. Note that a Dag can be triggered by a task with outlets=AssetAlias("xxx") if and only if the alias is resolved into Asset("s3://bucket/my-task"). The Dag runs whenever a task with outlet AssetAlias("out") gets associated with at least one asset at runtime, regardless of the asset’s identity. The downstream Dag is not triggered if no assets are associated to the alias for a particular given task run. This also means we can do conditional asset-triggering.

The asset alias is resolved to the assets during Dag parsing. Thus, if the “min_file_process_interval” configuration is set to a high value, there is a possibility that the asset alias may not be resolved. To resolve this issue, you can trigger Dag parsing.

```
with DAG(dag_id="asset-producer"):

    @task(outlets=[Asset("example-alias")])
    def produce_asset_events():
        pass

with DAG(dag_id="asset-alias-producer"):

    @task(outlets=[AssetAlias("example-alias")])
    def produce_asset_events(*, outlet_events):
        outlet_events[AssetAlias("example-alias")].add(Asset("s3://bucket/my-task"))

with DAG(dag_id="asset-consumer", schedule=Asset("s3://bucket/my-task")):
    ...

with DAG(dag_id="asset-alias-consumer", schedule=AssetAlias("example-alias")):
    ...

```

## Scheduling based on asset aliases (cont. 1)

In the example provided, once the Dag asset-alias-producer is executed, the asset alias AssetAlias("example-alias") will be resolved to Asset("s3://bucket/my-task"). However, the Dag asset-alias-consumer will have to wait for the next Dag re-parsing to update its schedule. To address this, Airflow will re-parse the Dags relying on the asset alias AssetAlias("example-alias") when it’s resolved into assets that these Dags did not previously depend on. As a result, both the “asset-consumer” and “asset-alias-consumer” Dags will be triggered after the execution of Dag asset-alias-producer.
