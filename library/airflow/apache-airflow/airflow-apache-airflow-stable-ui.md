---
title: "UI Overview"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/ui.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use UI Overview."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-ui-2.md
---

# UI Overview

> Source: https://airflow.apache.org/docs/apache-airflow/stable/ui.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use UI Overview.

The Airflow UI provides a powerful way to monitor, manage, and troubleshoot your data pipelines and data assets. As of Airflow 3, the UI has been refreshed with a modern look, support for dark and light themes, and a redesigned navigation experience.

This guide offers a reference-style walkthrough of key UI components, with annotated screenshots to help new and experienced users alike.

Note

Screenshots in this guide are available in both dark and light theme. Use the tabs above any screenshot to switch; your choice applies to every screenshot on the page. You can toggle themes in the Airflow UI from user settings located at the bottom corner.

Note

The Airflow 3 UI uses modern browser and CSS features. Use a current version of Chrome, Edge, Firefox, or Safari. Older browser versions that do not support modern CSS color functions such as oklch() or color-mix() may render the UI incorrectly.

## Home Page

The Home Page provides a high-level overview of the system state and recent activity. It is the default landing page in Airflow 3 and includes:
- Health indicators for system components such as the MetaDatabase, Scheduler, Triggerer, and Dag Processor
- Quick links to Dags filtered by status (e.g., Failed Dags, Running Dags, Active Dags)
- Dag and Task Instance history, showing counts and success/failure rates over a selectable time range
- Recent asset events, including materializations and triggered Dags

This page is useful for quickly assessing the health of your environment and identifying recent issues or asset-triggered events.

   Dark

     Light

## Dag List View

The Dag List View appears when you click the Dags tab in the main navigation bar. It displays all Dags available in your environment, with a clear summary of their status, recent runs, and configuration.

Each row includes:
- Dag ID
- Schedule and next run time
- Status of the latest Dag run
- Bar chart of recent runs
- Tags, which can be used for grouping or filtering Dags (e.g., example, produces)
- Pause/resume toggle
- Links to access Dag-level views

At the top of the view, you can:
- Use filters for Dag status, schedule state, and tags
- Use search or advanced search (⌘+K) to find specific Dags
- Sort the list using the dropdown (e.g., Latest Run Start Date)

   Dark

     Light

Some Dags in this list may interact with data assets. For example, Dags that are triggered by asset conditions may display popups showing upstream asset inputs.

   Dark

     Light

## Dag Details Page

Clicking a Dag from the list opens the Dag Details Page. This view offers centralized access to a Dag’s metadata, recent activity, and task-level diagnostics.

Key elements include:
- Dag metadata, including ID, owner, tags, schedule, and latest Dag version
- Action buttons to trigger the Dag, reparse it, or pause/resume
- Tabbed interface: Overview (recent failures, run counts, task logs); Grid View (status heatmap); Graph View (task dependencies); Runs (full run history); Tasks (aggregated stats); Events (system- or asset-triggered); Code (Dag source); and Details (extended metadata)

This page also includes a visual timeline of recent Dag runs and a log preview for failures, helping users quickly identify issues across runs.

   Dark

     Light

## Grid View

The Grid View is the primary interface for inspecting Dag runs and task states. It offers an interactive way to debug, retry, or monitor workflows over time.

Use Grid View to:
- Understand the status of recent Dag runs at a glance
- Identify failed or retried tasks by color and tooltip
- Take action by clicking a task cell to view logs or mark task instances as successful, failed, or cleared
- Filter tasks by name or partial ID
- Select a run range, like “last 25 runs” using the dropdown above the grid

Each row represents a task, and each column represents a Dag run. You can hover over any task instance for more detail, or click to drill down into logs and metadata.

   Dark

     Light
