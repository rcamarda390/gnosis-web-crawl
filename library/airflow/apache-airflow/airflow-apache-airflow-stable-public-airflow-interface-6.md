---
title: "Public Interface for Airflow 3.0+: Auth managers"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Public Interface for Airflow 3.0+: Auth managers."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-5.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-7.md
---

# Public Interface for Airflow 3.0+

> Source: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Public Interface for Airflow 3.0+: Auth managers.

## Auth managers

Auth managers are responsible of user authentication and user authorization in Airflow. All auth managers are derived from BaseAuthManager.

The auth manager interface itself (the BaseAuthManager class) is public, but the different implementations of auth managers are not (i.e. FabAuthManager).

You can read more about auth managers and how to write your own in [Auth manager](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/auth-manager/index.html).

## Connections

When creating Hooks, you can add custom Connections. You can read more about connections in [Connections](https://airflow.apache.org/docs/apache-airflow-providers/core-extensions/connections.html) for available Connections implemented in the community providers.

## Extra Links

When creating Hooks, you can add custom Extra Links that are displayed when the tasks are run. You can find out more about extra links in [Extra Links](https://airflow.apache.org/docs/apache-airflow-providers/core-extensions/extra-links.html) that also shows available extra links implemented in the community providers.

## Logging and Monitoring

You can extend the way how logs are written by Airflow. You can find out more about log writing in [Logging & Monitoring](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/logging-monitoring/index.html).

The [Writing logs](https://airflow.apache.org/docs/apache-airflow-providers/core-extensions/logging.html) that also shows available log writers implemented in the community providers.

## Decorators

Dag authors can use decorators to author Dags using the [TaskFlow](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-taskflow.md) concept. All Decorators derive from TaskDecorator.

The primary decorators for Dag authors are now in the airflow.sdk namespace: [dag()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.dag), [task()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.task), [asset()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.asset), [setup()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.setup), [task_group()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.task_group), [teardown()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.teardown), [chain()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.chain), [chain_linear()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.chain_linear), [cross_downstream()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.cross_downstream), [get_current_context()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.get_current_context) and [get_parsing_context()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.get_parsing_context).

Airflow has a set of Decorators that are considered public. You are free to extend their functionality by extending them:

Note

Decorators are now part of the airflow.sdk namespace. For detailed API documentation, see the [Task SDK Reference](https://airflow.apache.org/docs/task-sdk/stable/).

You can read more about creating custom Decorators in [Creating Custom @task Decorators](https://airflow.apache.org/docs/apache-airflow/stable/howto/create-custom-decorator.html).

## Email notifications

Airflow has a built-in way of sending email notifications and it allows to extend it by adding custom email notification classes. You can read more about email notifications in [Email Configuration](https://airflow.apache.org/docs/apache-airflow/stable/howto/email-config.html).

## Notifications

Airflow has a built-in extensible way of sending notifications using the various on_*_callback. You can read more about notifications in [Creating a Notifier](https://airflow.apache.org/docs/apache-airflow/stable/howto/notifications.html).

## Cluster Policies

Cluster Policies are the way to dynamically apply cluster-wide policies to the Dags being parsed or tasks being executed. You can read more about Cluster Policies in [Cluster Policies](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/cluster-policies.html).

## Lineage

Airflow can help track origins of data, what happens to it and where it moves over time. You can read more about lineage in [Lineage](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/lineage.html).
