---
title: "Best Practices: Using ExternalPythonOperator"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Using ExternalPythonOperator."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-13.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-15.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Using ExternalPythonOperator.

## Using ExternalPythonOperator

Added in version 2.4.

A bit more involved but with significantly less overhead, security, stability problems is to use the [airflow.providers.standard.operators.python.ExternalPythonOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/python/index.html#airflow.providers.standard.operators.python.ExternalPythonOperator). In the modern TaskFlow approach described in [Pythonic Dags with the TaskFlow API](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md). this also can be done with decorating your callable with @task.external_python decorator (recommended way of using the operator). It requires, however, that you have a pre-existing, immutable Python environment, that is prepared upfront. Unlike in [airflow.providers.standard.operators.python.PythonVirtualenvOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/python/index.html#airflow.providers.standard.operators.python.PythonVirtualenvOperator) you cannot add new dependencies to such pre-existing environment. All dependencies you need should be added upfront in your environment and available in all the workers in case your Airflow runs in a distributed environment.

This way you avoid the overhead and problems of re-creating the virtual environment but they have to be prepared and deployed together with Airflow installation. Usually people who manage Airflow installation need to be involved, and in bigger installations those are usually different people than Dag authors (DevOps/System Admins).

Those virtual environments can be prepared in various ways - if you use LocalExecutor they just need to be installed at the machine where scheduler is run, if you are using distributed Celery virtualenv installations, there should be a pipeline that installs those virtual environments across multiple machines, finally if you are using Docker Image (for example via Kubernetes), the virtualenv creation should be added to the pipeline of your custom image building.

## Using ExternalPythonOperator (cont. 1)

The benefits of the operator are:
- No setup overhead when running the task. The virtualenv is ready when you start running a task.
- You can run tasks with different sets of dependencies on the same workers - thus all resources are reused.
- There is no need to have access by workers to PyPI or private repositories. Less chance for transient errors resulting from networking.
- The dependencies can be pre-vetted by the admins and your security team, no unexpected, new code will be added dynamically. This is good for both, security and stability.
- Limited impact on your deployment - you do not need to switch to Docker containers or Kubernetes to make a good use of the operator.
- No need to learn more about containers, Kubernetes as a Dag author. Only knowledge of Python, requirements is required to author Dags this way.
