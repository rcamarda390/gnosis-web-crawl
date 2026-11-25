---
title: "Public Interface for Airflow 3.0+"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Public Interface for Airflow 3.0+."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-2.md
---

# Public Interface for Airflow 3.0+

> Source: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Public Interface for Airflow 3.0+.

Warning

This documentation covers the Public Interface for Airflow 3.0+

If you are using Airflow 2.x, please refer to the [Airflow 2.11 Public Interface Documentation](https://airflow.apache.org/docs/apache-airflow/2.11.0/public-airflow-interface.html) for the legacy interface.

The Public Interface of Apache Airflow is the collection of interfaces and behaviors in Apache Airflow whose changes are governed by semantic versioning. A user interacts with Airflow’s public interface by creating and managing Dags, managing tasks and dependencies, and extending Airflow capabilities by writing new executors, plugins, operators and providers. The Public Interface can be useful for building custom tools and integrations with other systems, and for automating certain aspects of the Airflow workflow.

The primary public interface for Dag authors and for task execution is the Airflow Task SDK, via the [airflow.sdk namespace](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-taskflow.md). Direct access to the metadata database from task code is no longer allowed. Instead, use the [Stable REST API](https://airflow.apache.org/docs/apache-airflow/stable/stable-rest-api-ref.html), [Python Client](https://github.com/apache/airflow-client-python), or Task Context methods.

For comprehensive Task SDK documentation, see the [Task SDK Reference](https://airflow.apache.org/docs/task-sdk/stable/).

## Using Airflow Public Interfaces

Note

As of Airflow 3.0, users should use the airflow.sdk namespace as the official Public Interface, as defined in [AIP-72](https://cwiki.apache.org/confluence/display/AIRFLOW/AIP-72+Task+Execution+Interface+aka+Task+SDK).

Direct interaction with internal modules or the metadata database is not possible. For stable, production-safe integration, it is recommended to use:
- The official REST API
- The Python Client SDK (airflow-client-python)
- The new Task SDK (airflow.sdk)

Related docs: - [Release Notes 3.0](https://airflow.apache.org/docs/apache-airflow/stable/release_notes.html) - [Task SDK Overview](https://airflow.apache.org/docs/apache-airflow/stable/concepts/taskflow.html)

The following are some examples of the public interface of Airflow:
- When you are writing your own operators or hooks. This is commonly done when no hook or operator exists for your use case, or perhaps when one exists but you need to customize the behavior.
- When writing new [Plugins](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/plugins.html) that extend Airflow’s functionality beyond Dag building blocks. Secrets, Timetables, Triggers, Listeners are all examples of such functionality. This is usually done by users who manage Airflow instances.
- Bundling custom Operators, Hooks, Plugins and releasing them together via [providers](https://airflow.apache.org/docs/apache-airflow-providers/index.html) - this is usually done by those who intend to provide a reusable set of functionality for external services or applications Airflow integrates with.
- Using the taskflow API to write tasks
- Relying on the consistent behavior of Airflow objects

## Using Airflow Public Interfaces (cont. 1)

One aspect of “public interface” is extending or using Airflow Python classes and functions. The classes and functions mentioned below can be relied on to maintain backwards-compatible signatures and behaviours within MAJOR version of Airflow. On the other hand, classes and methods starting with _ (also known as protected Python methods) and __ (also known as private Python methods) are not part of the Public Airflow Interface and might change at any time.

You can also use Airflow’s Public Interface via the [Stable REST API](https://airflow.apache.org/docs/apache-airflow/stable/stable-rest-api-ref.html) (based on the OpenAPI specification). For specific needs you can also use the [Airflow Command Line Interface (CLI)](https://airflow.apache.org/docs/apache-airflow/stable/cli-and-env-variables-ref.html) though its behaviour might change in details (such as output format and available flags) so if you want to rely on those in programmatic way, the Stable REST API is recommended.
