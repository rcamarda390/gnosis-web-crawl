---
title: "Executor: Writing Dags and Tasks"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Executor: Writing Dags and Tasks."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor-4.md
---

# Executor

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Executor: Writing Dags and Tasks.

## Writing Dags and Tasks

Note

If a Dag specifies a task to use an executor that is not configured, the Dag will fail to parse and a warning dialog will be shown in the Airflow UI. Please ensure that all executors you wish to use are specified in Airflow configuration on any host/container that is running an Airflow component (scheduler, workers, etc).

To specify an executor for a task, make use of the executor parameter on Airflow Operators:

```
BashOperator(
    task_id="hello_world",
    executor="LocalExecutor",
    bash_command="echo 'hello world!'",
)

```

```
@task(executor="LocalExecutor")
def hello_world():
    print("hello world!")

```

To specify an executor for an entire Dag, make use of the existing Airflow mechanism of default arguments. All tasks in the Dag will then use the specified executor (unless explicitly overridden by a specific task):

```
def hello_world():
    print("hello world!")

def hello_world_again():
    print("hello world again!")

with DAG(
    dag_id="hello_worlds",
    default_args={"executor": "LocalExecutor"},  # Applies to all tasks in the Dag
) as dag:
    # All tasks will use the executor from default args automatically
    hw = hello_world()
    hw_again = hello_world_again()

```

Note

Tasks store the executor they were configured to run on in the Airflow database. Changes are reflected after each parsing of a Dag.

## Monitoring

When using a single executor, Airflow metrics will behave as they were <2.9. But if multiple executors are configured then the executor metrics (executor.open_slots, executor.queued_slots, and executor.running_tasks) will be published for each executor configured, with the executor name appended to the metric name (e.g. executor.open_slots.<executor class name>).

Logging works the same as the single executor use case.

## Statically-coded Hybrid Executors

There were two “statically coded” executors, but they are no longer supported starting from Airflow 3.0.0.

These executors are hybrids of two different executors: the [LocalKubernetesExecutor](https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/local_kubernetes_executor.html) and the [CeleryKubernetesExecutor](https://airflow.apache.org/docs/apache-airflow-providers-celery/stable/celery_kubernetes_executor.html). Their implementation is not native or intrinsic to core Airflow. These hybrid executors instead make use of the queue field on Task Instances to indicate and persist which sub-executor to run on. This is a misuse of the queue field and makes it impossible to use it for its intended purpose when using these hybrid executors.

Executors such as these also require hand crafting new “concrete” classes to create each permutation of possible combinations of executors. This is untenable as more executors are created and leads to more maintenance overhead. Bespoke coding effort should not be required to use any combination of executors.

Therefore using these types of executors is no longer supported starting from Airflow 3.0.0. It’s recommended to use the Using Multiple Executors Concurrently feature instead.

## Writing Your Own Executor

All Airflow executors implement a common interface so that they are pluggable and any executor has access to all abilities and integrations within Airflow. Primarily, the Airflow scheduler uses this interface to interact with the executor, but other components such as logging and CLI do as well. The public interface is the BaseExecutor. You can look through the code for the most detailed and up to date interface, but some important highlights are outlined below.

Note

For more information about Airflow’s public interface see [Public Interface for Airflow 3.0+](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface.md).

Some reasons you may want to write a custom executor include:
- An executor does not exist which fits your specific use case, such as a specific tool or service for compute.
- You’d like to use an executor that leverages a compute service from your preferred cloud provider.
- You have a private tool/service for task execution that is only available to you or your organization.
