---
title: "Best Practices: Using PythonVirtualenvOperator (cont. 2)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Using PythonVirtualenvOperator (cont. 2)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-12.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-14.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Using PythonVirtualenvOperator (cont. 2).

## Using PythonVirtualenvOperator (cont. 2)

There are certain limitations and overhead introduced by this operator:
- Your python callable has to be serializable. There are a number of python objects that are not serializable using standard pickle library. You can mitigate some of those limitations by using dill library but even that library does not solve all the serialization limitations.
- All dependencies that are not available in the Airflow environment must be locally imported in the callable you use and the top-level Python code of your Dag should not import/use those libraries.
- The virtual environments are run in the same operating system, so they cannot have conflicting system-level dependencies (apt or yum installable packages). Only Python dependencies can be independently installed in those environments.
- The operator adds a CPU, networking and elapsed time overhead for running each task - Airflow has to re-create the virtualenv from scratch for each task
- The workers need to have access to PyPI or private repositories to install dependencies
- The dynamic creation of virtualenv is prone to transient failures (for example when your repo is not available or when there is a networking issue with reaching the repository)
- It’s easy to fall into a “too” dynamic environment - since the dependencies you install might get upgraded and their transitive dependencies might get independent upgrades you might end up with the situation where your task will stop working because someone released a new version of a dependency or you might fall a victim of “supply chain” attack where new version of a dependency might become malicious
- The tasks are only isolated from each other via running in different environments. This makes it possible that running tasks will still interfere with each other - for example subsequent tasks executed on the same worker might be affected by previous tasks creating/modifying files etc.

## Using PythonVirtualenvOperator (cont. 3)

You can see detailed examples of using [airflow.providers.standard.operators.python.PythonVirtualenvOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/python/index.html#airflow.providers.standard.operators.python.PythonVirtualenvOperator) in [this section in the TaskFlow API tutorial](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md).
