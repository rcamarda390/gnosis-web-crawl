---
title: "Dags: Dag pausing, deactivation and deletion"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags: Dag pausing, deactivation and deletion."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-11.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-13.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags: Dag pausing, deactivation and deletion.

## Dag pausing, deactivation and deletion

The Dags have several states when it comes to being “not running”. Dags can be paused, deactivated and finally all metadata for the Dag can be deleted.

A Dag can be paused through the UI or API after the scheduler has stored it in the database. Paused Dags do not schedule task instances, although you can trigger manual runs. When a Dag is paused, running tasks are allowed to complete and downstream tasks remain in the scheduled state until the Dag is unpaused.

You can also drain a Dag before pausing it. Draining stops the scheduler from creating new Dag runs – scheduled and asset-triggered alike – while letting already queued or running Dag runs continue to schedule tasks. As with a paused Dag, you can still trigger runs explicitly. After the outstanding Dag runs finish, the scheduler automatically changes the Dag to paused. A backfill started while the Dag is draining extends the drain until its Dag runs have been created and finished. While a Dag is draining, you can cancel the drain to make the Dag active again.

## Dag pausing, deactivation and deletion (cont. 1)

A manual run, backfill or asset materialization on a paused Dag can drain the Dag instead of unpausing it. Choose Drain under Dag is paused in the UI form, or set drain_dag to true in the REST API request. This changes the whole Dag, not only the new run: unfinished Dag runs can start or resume, except those held by paused backfills. Paused backfills remain paused, and their unfinished runs prevent draining from completing until those backfills are resumed and their runs finish. The scheduler creates no scheduled or asset-triggered Dag runs, and the Dag pauses again once all unfinished runs finish. The Dag starts draining in the same transaction that creates the run, so if the run is rejected, the Dag stays paused. Setting drain_dag on an active Dag drains it the same way, so the Dag also ends up paused. Because it changes the Dag’s scheduling state, drain_dag requires the same permission as pausing the Dag, in addition to the permission to create the run.

Dags can be deactivated (do not confuse it with Active tag in the UI) by removing them from the DAGS_FOLDER. When the Dag processor parses the DAGS_FOLDER and misses the Dag that it had seen before and stored in the database it will set it as deactivated. The metadata and history of the Dag is kept for deactivated Dags and when the Dag is re-added to the DAGS_FOLDER it will be again activated and history will be visible. You cannot activate/deactivate Dag via UI or API, this can only be done by removing files from the DAGS_FOLDER. Once again - no data for historical runs of the Dag are lost when it is deactivated by the scheduler. Note that the Active tab in Airflow UI refers to Dags that are not both Activated and Not paused so this might initially be a little confusing.

You can’t see the deactivated Dags in the UI - you can sometimes see the historical runs, but when you try to see the information about those you will see the error that the Dag is missing.

## Dag pausing, deactivation and deletion (cont. 2)

You can also delete the Dag metadata from the metadata database using UI or API, but it does not always result in disappearing of the Dag from the UI - which might be also initially a bit confusing. If the Dag is still in DAGS_FOLDER when you delete the metadata, the Dag will re-appear as the Dag processor will parse the folder, only historical runs information for the Dag will be removed.

This all means that if you want to actually delete a Dag and its all historical metadata, you need to do it in three steps:
- pause the Dag
- delete the historical metadata from the database, via UI or API
- delete the Dag file from the DAGS_FOLDER and wait until it becomes inactive
