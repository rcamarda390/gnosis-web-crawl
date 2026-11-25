---
title: "UI Overview: Graph View"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/ui.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use UI Overview: Graph View."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-ui.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-ui-3.md
---

# UI Overview

> Source: https://airflow.apache.org/docs/apache-airflow/stable/ui.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use UI Overview: Graph View.

## Graph View

The Graph View shows the logical structure of your Dag - how tasks are connected, what order they run in, and how branching or retries are configured.

This view is helpful when:
- Debugging why a task didn’t run (e.g., skipped due to a trigger rule)
- Understanding task dependencies across complex pipelines
- Inspecting run-specific task states (e.g., success, failed, upstream failed)

Each node represents a task. Edges show the dependencies between them. You can click any task to view its metadata and recent run history.

Use the dropdown at the top to switch between Dag runs and see how task states changed across executions.

   Dark

     Light

## Dag Tabs

In addition to the interactive views like Grid and Graph, the Dag Details page includes several other tabs that provide deeper insights and metadata:

## Runs Tab

The Runs tab displays a sortable table of all Dag runs, along with their status, execution duration, run type, and Dag version.

   Dark

     Light

## Tasks Tab

The Tasks tab shows metadata for each task in the Dag, including operator type, trigger rule, most recent run status, and run history.

   Dark

     Light

## Events Tab

The Events tab surfaces structured events related to the Dag, such as Dag triggers and version patches. This tab is especially useful for Dag versioning and troubleshooting changes.

   Dark

     Light

## Code Tab

The Code tab displays the current version of the Dag definition, including the timestamp of the last parse. Users can view the code for any specific Dag version.

   Dark

     Light

## Details Tab

The Details tab provides configuration details and metadata for the Dag, including schedule, file location, concurrency limits, and version identifiers.

   Dark

     Light

## Versions Tab

Added in version 3.4.0.

The Versions tab compares two versions of the Dag. Pick a version in Compare from and another in Compare to, and the tab lists every change between them: the path of what changed, whether it was added, changed or removed, its category (for example task, schedule, param or asset) and its impact. Changes that affect execution, such as a task’s operator or retries, are marked separately from metadata-only changes like a description or tag.

The Before and After columns, and the names in each path, are shown only to users who can read the Dag’s code. Other users still see what kind of change was made, with identifying names in the path masked and the values marked as hidden. A large comparison is cut at 500 changes by default; set Max changes (up to 5000) to see more. The selected versions are kept in the URL, so a comparison can be shared as a link.

   Dark

     Light

## Dag Run View

Each Dag Run has its own view, accessible by selecting a specific row in the Dag’s Runs tab. The Dag Run view displays metadata about the selected run, as well as task-level details, rendered code, and more.

   Dark

     Light

Key elements include:
- Dag Run metadata, including logical date, run type, duration, Dag version, and parsed time
- Action buttons to clear or mark the run, or add a note
- A persistent Grid View sidebar, which shows task durations and states across recent Dag runs. This helps spot recurring issues or performance trends at a glance.
