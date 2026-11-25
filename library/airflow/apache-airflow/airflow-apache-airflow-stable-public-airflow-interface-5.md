---
title: "Public Interface for Airflow 3.0+: Extra Links"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Public Interface for Airflow 3.0+: Extra Links."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-4.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-6.md
---

# Public Interface for Airflow 3.0+

> Source: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Public Interface for Airflow 3.0+: Extra Links.

## Extra Links

Extra links are dynamic links that could be added to Airflow independently from custom Operators. Normally they can be defined by the Operators, but plugins allow you to override the links on a global level.

You can read more about the Extra Links in [Define an operator extra link](https://airflow.apache.org/docs/apache-airflow/stable/howto/define-extra-link.html).

## Using Public Interface to integrate with external services and applications

Tasks in Airflow can orchestrate external services via Hooks and Operators. The core functionality of Airflow (such as authentication) can also be extended to leverage external services. You can read more about providers [providers](https://airflow.apache.org/docs/apache-airflow-providers/index.html) and core extensions they can provide in [providers](https://airflow.apache.org/docs/apache-airflow-providers/core-extensions/index.html).

## Executors

Executors are the mechanism by which task instances get run. All executors are derived from BaseExecutor. There are several executor implementations built-in Airflow, each with their own unique characteristics and capabilities.

The executor interface itself (the BaseExecutor class) is public, but the built-in executors are not (i.e. KubernetesExecutor, LocalExecutor, etc). This means that, to use KubernetesExecutor as an example, we may make changes to KubernetesExecutor in minor or patch Airflow releases which could break an executor that subclasses KubernetesExecutor. This is necessary to allow Airflow developers sufficient freedom to continue to improve the executors we offer. Accordingly, if you want to modify or extend a built-in executor, you should incorporate the full executor code into your project so that such changes will not break your derivative executor.

You can read more about executors and how to write your own in [Executor](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor.md).

Added in version 2.6: The executor interface has been present in Airflow for quite some time but prior to 2.6, there was executor-specific code elsewhere in the codebase. As of version 2.6 executors are fully decoupled, in the sense that Airflow core no longer needs to know about the behavior of specific executors. You could have succeeded with implementing a custom executor before Airflow 2.6, and a number of people did, but there were some hard-coded behaviours that preferred in-built executors, and custom executors could not provide full functionality that built-in executors had.

## Dag Importers

This is an [experimental feature](https://airflow.apache.org/docs/apache-airflow/stable/release-process.html#experimental).

Dag importers turn the contents of a Dag bundle into Dags, which lets Airflow load Dags from formats other than Python files. All Dag importers derive from [AbstractDagImporter](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.importers.AbstractDagImporter).

The importer interface, as listed in the [Task SDK API reference](https://airflow.apache.org/docs/task-sdk/stable/api.html), is public, but it may still change in a minor release while it is being stabilized.

You can read more about Dag importers and how to write your own in [Dag Importers](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/dag-importers.html).

Added in version 3.4.0.

## Secrets Backends

Airflow can be configured to rely on secrets backends to retrieve [Connection](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Connection) and [Variable](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Variable). All secrets backends derive from [BaseSecretsBackend](https://airflow.apache.org/docs/apache-airflow/stable/_api/airflow/secrets/base_secrets/index.html#airflow.secrets.base_secrets.BaseSecretsBackend).

All Secrets Backend implementations are public. You can extend their functionality:

You can read more about Secret Backends in [Secrets Backend](https://airflow.apache.org/docs/apache-airflow/stable/security/secrets/secrets-backend/index.html). You can also find all the available Secrets Backends implemented in community providers in [Secret backends](https://airflow.apache.org/docs/apache-airflow-providers/core-extensions/secrets-backends.html).
