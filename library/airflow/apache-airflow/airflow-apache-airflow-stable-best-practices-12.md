---
title: "Best Practices: Handling conflicting/complex Python dependencies (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Handling conflicting/complex Python dependencies (cont. 1)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-11.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-13.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Handling conflicting/complex Python dependencies (cont. 1).

## Handling conflicting/complex Python dependencies (cont. 1)

There are a number of strategies that can be employed to mitigate the problem. And while dealing with dependency conflict in custom operators is difficult, it’s actually quite a bit easier when it comes to using [airflow.providers.standard.operators.python.PythonVirtualenvOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/python/index.html#airflow.providers.standard.operators.python.PythonVirtualenvOperator) or [airflow.providers.standard.operators.python.ExternalPythonOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/python/index.html#airflow.providers.standard.operators.python.ExternalPythonOperator) - either directly using classic “operator” approach or by using tasks decorated with @task.virtualenv or @task.external_python decorators if you use TaskFlow.

Let’s start from the strategies that are easiest to implement (having some limits and overhead), and we will gradually go through those strategies that requires some changes in your Airflow deployment.

## Using PythonVirtualenvOperator

This is simplest to use and most limited strategy. The PythonVirtualenvOperator allows you to dynamically create a virtualenv that your Python callable function will execute in. In the modern TaskFlow approach described in [Pythonic Dags with the TaskFlow API](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md). this also can be done with decorating your callable with @task.virtualenv decorator (recommended way of using the operator). Each [airflow.providers.standard.operators.python.PythonVirtualenvOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/python/index.html#airflow.providers.standard.operators.python.PythonVirtualenvOperator) task can have its own independent Python virtualenv (dynamically created every time the task is run) and can specify fine-grained set of requirements that need to be installed for that task to execute.

The operator takes care of:
- creating the virtualenv based on your environment
- serializing your Python callable and passing it to execution by the virtualenv Python interpreter
- executing it and retrieving the result of the callable and pushing it via xcom if specified

## Using PythonVirtualenvOperator (cont. 1)

The benefits of the operator are:
- There is no need to prepare the venv upfront. It will be dynamically created before task is run, and removed after it is finished, so there is nothing special (except having virtualenv package in your Airflow dependencies) to make use of multiple virtual environments
- You can run tasks with different sets of dependencies on the same workers - thus Memory resources are reused (though see below about the CPU overhead involved in creating the venvs).
- In bigger installations, Dag authors do not need to ask anyone to create the venvs for you. As a Dag author, you only have to have virtualenv dependency installed and you can specify and modify the environments as you see fit.
- No changes in deployment requirements - whether you use Local virtualenv, or Docker, or Kubernetes, the tasks will work without adding anything to your deployment.
- No need to learn more about containers, Kubernetes as a Dag author. Only knowledge of Python requirements is required to author Dags this way.
