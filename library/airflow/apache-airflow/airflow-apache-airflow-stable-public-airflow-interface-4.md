---
title: "Public Interface for Airflow 3.0+: Public Airflow utilities"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Public Interface for Airflow 3.0+: Public Airflow utilities."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-public-airflow-interface-5.md
---

# Public Interface for Airflow 3.0+

> Source: https://airflow.apache.org/docs/apache-airflow/stable/public-airflow-interface.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Public Interface for Airflow 3.0+: Public Airflow utilities.

## Public Airflow utilities

When writing or extending Hooks and Operators, Dag authors and developers can use the following classes:
- The [Connection](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Connection), which provides access to external service credentials and configuration.
- The [Variable](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.Variable), which provides access to Airflow configuration variables.
- The XCom which are used to access to inter-task communication data.

Connection and Variable operations should be performed through the Task Context using [get_current_context()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.get_current_context) and the task instance’s methods, or through the airflow.sdk namespace. Direct database access to Connection and Variable models is no longer allowed from task code.

Example of accessing Connections and Variables through Task Context:

```
from airflow.sdk import get_current_context

def my_task():
    context = get_current_context()

    conn = context["conn"]
    my_connection = conn.get("my_connection_id")

    var = context["var"]
    my_variable = var.value.get("my_variable_name")

```

Example of using airflow.sdk namespace directly:

```
from airflow.sdk import Connection, Variable

conn = Connection.get("my_connection_id")
var = Variable.get("my_variable_name")

```

You can read more about the public Airflow utilities in [Managing Connections](https://airflow.apache.org/docs/apache-airflow/stable/howto/connection.html), [Variables](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-variables.md), [XComs](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-xcoms.md)

Reference for classes used for the utilities are here:

Note

Connection, Variable, and XCom classes are now part of the airflow.sdk namespace. For detailed API documentation, see the [Task SDK Reference](https://airflow.apache.org/docs/task-sdk/stable/).

## Public Exceptions

When writing the custom Operators and Hooks, you can handle and raise public Exceptions that Airflow exposes:

## Public Utility classes

## Using Public Interface to extend Airflow capabilities

Airflow uses Plugin mechanism to extend Airflow platform capabilities. They allow to extend Airflow UI but also they are the way to expose the below customizations (Triggers, Timetables, Listeners, etc.). Providers can also implement plugin endpoints and customize Airflow UI and the customizations.

You can read more about plugins in [Plugins](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/plugins.html). You can read how to extend Airflow UI in [Customize view of Apache from Airflow web UI](https://airflow.apache.org/docs/apache-airflow/stable/howto/custom-view-plugin.html). Note that there are some simple customizations of the UI that do not require plugins - you can read more about them in [Customizing the UI](https://airflow.apache.org/docs/apache-airflow/stable/howto/customize-ui.html).

Here are the ways how Plugins can be used to extend Airflow:

## Triggers

Airflow uses Triggers to implement asyncio compatible Deferrable Operators. All Triggers derive from [BaseTrigger](https://airflow.apache.org/docs/apache-airflow/stable/_api/airflow/triggers/base/index.html#airflow.triggers.base.BaseTrigger).

Airflow has a set of Triggers that are considered public. You are free to extend their functionality by extending them:

You can read more about Triggers in [Deferrable Operators & Triggers](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/deferring.html).

## Timetables

Custom timetable implementations provide Airflow’s scheduler additional logic to schedule Dag runs in ways not possible with built-in schedule expressions. All Timetables derive from [Timetable](https://airflow.apache.org/docs/apache-airflow/stable/_api/airflow/timetables/base/index.html#airflow.timetables.base.Timetable).

Airflow has a set of Timetables that are considered public. You are free to extend their functionality by extending them:

You can read more about Timetables in [Customizing Dag Scheduling with Timetables](https://airflow.apache.org/docs/apache-airflow/stable/howto/timetable.html).

## Listeners

Listeners enable you to respond to Dag/Task lifecycle events.

This is implemented via ListenerManager class that provides hooks that can be implemented to respond to Dag/Task lifecycle events.

Added in version 2.5: Listener public interface has been added in version 2.5.

You can read more about Listeners in [Listeners](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/listeners.html).
