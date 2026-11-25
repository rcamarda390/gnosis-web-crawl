---
title: "Executor: Optional Interface Methods to Implement"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Executor: Optional Interface Methods to Implement."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor-4.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor-6.md
---

# Executor

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Executor: Optional Interface Methods to Implement.

## Optional Interface Methods to Implement

The following methods aren’t required to override to have a functional Airflow executor. However, some powerful capabilities and stability can come from implementing them:
- start: The Airflow scheduler job will call this method after it initializes the executor object. Any additional setup required by the executor can be completed here.
- end: The Airflow scheduler job will call this method as it is tearing down. Any synchronous cleanup required to finish running jobs should be done here.
- terminate: More forcefully stop the executor, even killing/stopping in-flight tasks instead of synchronously waiting for completion.
- try_adopt_task_instances: Tasks that have been abandoned (e.g. from a scheduler job that died) are provided to the executor to adopt or otherwise handle them via this method. Any tasks that cannot be adopted (by default the BaseExecutor assumes all cannot be adopted) should be returned. Successfully adopted unfinished tasks occupy executor parallelism slots until completion is reported.
- get_cli_commands: Executors may vend CLI commands to users by implementing this method, see the CLI section below for more details.
- get_task_log: Executors may vend log messages to Airflow task logs by implementing this method, see the Logging section below for more details.

## Compatibility Attributes

The BaseExecutor class interface contains a set of attributes that Airflow core code uses to check the features that your executor is compatible with. When writing your own Airflow executor be sure to set these correctly for your use case. Each attribute is simply a boolean to enable/disable a feature or indicate that a feature is supported/unsupported by the executor:
- supports_pickling: Whether or not the executor supports reading pickled Dags from the Database before execution (rather than reading the Dag definition from the file system).
- sentry_integration: If the executor supports [Sentry](https://sentry.io), this should be a import path to a callable that creates the integration. For example, CeleryExecutor sets this to "sentry_sdk.integrations.celery.CeleryIntegration".
- is_local: Whether or not the executor is remote or local. See the Executor Types section above.
- is_single_threaded: Whether or not the executor is single threaded. This is particularly relevant to what database backends are supported. Single threaded executors can run with any backend, including SQLite.
- is_production: Whether or not the executor should be used for production purposes. A UI message is displayed to users when they are using a non-production ready executor.
- serve_logs: Whether or not the executor supports serving logs, see [Logging for Tasks](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/logging-monitoring/logging-tasks.html).
- supports_task_instance_uuid: Whether task submission, adoption, result decoding and cleanup all use task-instance UUIDs. Defaults to False to support existing provider releases. LocalExecutor enables this capability.

Added in version 3.4.0: The supports_task_instance_uuid capability, TaskInstanceUuid, and the get_workload_key and get_task_key helpers.
