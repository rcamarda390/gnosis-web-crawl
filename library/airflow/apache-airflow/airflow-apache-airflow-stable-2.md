---
title: "What is Airflow®?: Why Airflow®?"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/index.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-10-12"
task: "Use What is Airflow®?: Why Airflow®?."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable.md
---

# What is Airflow®?

> Source: https://airflow.apache.org/docs/apache-airflow/stable/index.html · Verified against: airflow.apache.org stable Needs verification 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use What is Airflow®?: Why Airflow®?.

## Why Airflow®?

Airflow is a platform for orchestrating batch workflows. It offers a flexible framework with a wide range of built-in operators and makes it easy to integrate with new technologies.

If your workflows have a clear start and end and run on a schedule, they’re a great fit for Airflow Dags.

If you prefer coding over clicking, Airflow is built for you. Defining workflows as Python code provides several key benefits:
- Version control: Track changes, roll back to previous versions, and collaborate with your team.
- Team collaboration: Multiple developers can work on the same workflow codebase.
- Testing: Validate pipeline logic through unit and integration tests.
- Extensibility: Customize workflows using a large ecosystem of existing components — or build your own.

Airflow’s rich scheduling and execution semantics make it easy to define complex, recurring pipelines. From the web interface, you can manually trigger Dags, inspect logs, and monitor task status. You can also backfill Dag runs to process historical data, or rerun only failed tasks to minimize cost and time.

The Airflow platform is highly customizable. With the [Public Interface for Airflow 3.0+](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface.md) you can extend and adapt nearly every part of the system — from operators to UI plugins to execution logic.

Because Airflow is open source, you’re building on components developed, tested, and maintained by a global community. You’ll find a wealth of learning resources, including blog posts, books, and conference talks — and you can connect with others via the [community](https://airflow.apache.org/community), [Slack](https://s.apache.org/airflow-slack), and mailing lists.

## Why not Airflow®?

If you prefer clicking over coding, Airflow might not be the best fit. The web UI simplifies workflow management, and the developer experience is continuously improving, but defining workflows as code is central to how Airflow works — so some coding is always required.
