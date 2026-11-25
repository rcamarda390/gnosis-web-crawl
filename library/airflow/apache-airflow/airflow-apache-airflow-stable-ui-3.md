---
title: "UI Overview: Dag Run Tabs"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/ui.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use UI Overview: Dag Run Tabs."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-ui.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-ui-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-ui-4.md
---

# UI Overview

> Source: https://airflow.apache.org/docs/apache-airflow/stable/ui.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use UI Overview: Dag Run Tabs.

## Dag Run Tabs

### Task Instances

Displays the status and metadata for each task instance within the Dag Run. Columns include:
- Task ID
- State
- Start and End Dates
- Try Number
- Operator Type
- Duration
- Dag Version

Each row also includes a mini Gantt-style timeline that visually represents the task’s duration.

### Events

If available, this tab lists system-level or asset-triggered events that contributed to this Dag Run’s execution.

### Code

Displays the Dag source code as it was at the time this run was parsed. This view is helpful for debugging version drift or comparing behavior across Dag Runs that used different code.

Dag Run code for hello >> airflow():

   Dark

     Light

Dag Run code for hello >> world():

   Dark

     Light

### Details

Provides extended metadata for the Dag Run, including:
- Run ID and Trigger Type
- Queued At, Start and End Time, and Duration
- Data Interval boundaries
- Trigger Source and Run Config
- Dag Version ID and Bundle Name

   Dark

     Light

### Graph View

Shows the Dag’s task dependency structure overlaid with the status of each task in this specific run. This is useful for visual debugging of task failure paths or identifying downstream blockers.

Each node includes a visual indicator of task duration.

   Dark

     Light

## Dag Trigger Window

### Single Run

The Single Run window allows you to trigger a Dag run.

   Dark

     Light

### Backfill

The Backfill window allows you to trigger a Dag run for past dates.

   Dark

     Light

## Task Instance View

When you click on a specific task from the Dag Run view, you’re brought to the Task Instance View, which shows detailed logs and metadata for that individual task execution.

   Dark

     Light

## Task Instance Tabs

Each task instance has a tabbed view providing access to logs, rendered templates, XComs, and execution metadata.

### Logs

The default tab shows the task logs, which include system output, error messages, and traceback information. This is the first place to look when a task fails.

### Rendered Templates

Displays the rendered version of templated fields in your task. Useful for debugging context variables or verifying dynamic content.

### XCom

Shows any values pushed via XCom.push() or returned from Python functions when using TaskFlow.

   Dark

     Light

### Events

If present, displays relevant events related to this specific task instance execution.

### Code

Shows the Dag source code parsed at the time of execution. This helps verify what version of the Dag the task ran with.

### Details

Displays runtime metadata about the task instance, including:
- Task ID and State
- Dag Run ID, Dag Version, and Bundle Name
- Operator used and runtime duration
- Pool and slot usage
- Executor and configuration

   Dark

     Light
