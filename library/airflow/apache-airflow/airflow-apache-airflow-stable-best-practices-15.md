---
title: "Best Practices: Using ExternalPythonOperator (cont. 2)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Using ExternalPythonOperator (cont. 2)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-14.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-16.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Using ExternalPythonOperator (cont. 2).

## Using ExternalPythonOperator (cont. 2)

The drawbacks:
- Your environment needs to have the virtual environments prepared upfront. This usually means that you cannot change it on the fly, adding new or changing requirements require at least an Airflow re-deployment and iteration time when you work on new versions might be longer.
- Your python callable has to be serializable. There are a number of python objects that are not serializable using standard pickle library. You can mitigate some of those limitations by using dill library but even that library does not solve all the serialization limitations.
- All dependencies that are not available in Airflow environment must be locally imported in the callable you use and the top-level Python code of your Dag should not import/use those libraries.
- The virtual environments are run in the same operating system, so they cannot have conflicting system-level dependencies (apt or yum installable packages). Only Python dependencies can be independently installed in those environments
- The tasks are only isolated from each other via running in different environments. This makes it possible that running tasks will still interfere with each other - for example subsequent tasks executed on the same worker might be affected by previous tasks creating/modifying files etc.

## Using ExternalPythonOperator (cont. 3)

You can think about the PythonVirtualenvOperator and ExternalPythonOperator as counterparts - that make it smoother to move from development phase to production phase. As a Dag author you’d normally iterate with dependencies and develop your Dag using PythonVirtualenvOperator (thus decorating your tasks with @task.virtualenv decorators) while after the iteration and changes you would likely want to change it for production to switch to the ExternalPythonOperator (and @task.external_python) after your DevOps/System Admin teams deploy your new dependencies in pre-existing virtualenv in production. The nice thing about this is that you can switch the decorator back at any time and continue developing it “dynamically” with PythonVirtualenvOperator.

You can see detailed examples of using [airflow.providers.standard.operators.python.ExternalPythonOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/python/index.html#airflow.providers.standard.operators.python.ExternalPythonOperator) in [TaskFlow External Python example](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md)

## Using DockerOperator or Kubernetes Pod Operator

Another strategy is to use the [airflow.providers.docker.operators.docker.DockerOperator](https://airflow.apache.org/docs/apache-airflow-providers-docker/stable/_api/airflow/providers/docker/operators/docker/index.html#airflow.providers.docker.operators.docker.DockerOperator) [airflow.providers.cncf.kubernetes.operators.pod.KubernetesPodOperator](https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/_api/airflow/providers/cncf/kubernetes/operators/pod/index.html#airflow.providers.cncf.kubernetes.operators.pod.KubernetesPodOperator) Those require that Airflow has access to a Docker engine or Kubernetes cluster.

Similarly as in case of Python operators, the taskflow decorators are handy for you if you would like to use those operators to execute your callable Python code.

However, it is far more involved - you need to understand how Docker/Kubernetes Pods work if you want to use this approach, but the tasks are fully isolated from each other and you are not even limited to running Python code. You can write your tasks in any Programming language you want. Also your dependencies are fully independent from Airflow ones (including the system level dependencies) so if your task require a very different environment, this is the way to go.

Added in version 2.2.

As of version 2.2 of Airflow you can use @task.docker decorator to run your functions with DockerOperator.

Added in version 2.4.

As of version 2.4 of Airflow you can use @task.kubernetes decorator to run your functions with KubernetesPodOperator.
