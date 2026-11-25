---
title: "Airflow 101: Building Your First Workflow: Testing Task Instances and Dag Runs"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Airflow 101: Building Your First Workflow: Testing Task Instances and Dag Runs."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals-5.md
---

# Airflow 101: Building Your First Workflow

> Source: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Airflow 101: Building Your First Workflow: Testing Task Instances and Dag Runs.

## Testing Task Instances and Dag Runs

You can test specific task instances for a designated logical date. This simulates the scheduler running your task for a particular date and time.

Note

Notice that the Scheduler runs your task for a specific date and time, not necessarily at that date or time. The logical date is the timestamp that a Dag run is named after, and it typically corresponds to the end of the time period your workflow is operating on - or the time at which the Dag run was manually triggered.

Airflow uses this logical date to organize and track each run; it’s how you refer to a specific execution in the UI, logs, and code. When triggering a Dag via the UI or API, you can supply your own logical date to run the workflow as of a specific point in time.

```
# command layout: command subcommand [dag_id] [task_id] [(optional) date]

# testing print_date
airflow tasks test tutorial print_date 2015-06-01

# testing sleep
airflow tasks test tutorial sleep 2015-06-01

```

You can also see how your templates get rendered by running:

```
# testing templated
airflow tasks test tutorial templated 2015-06-01

```

This command will provide detailed logs and execute your bash command.

Keep in mind that the airflow tasks test command runs task instances locally, outputs their logs to stdout, and doesn’t track state in the database. This is a handy way to test individual task instances.

Similarly, airflow dags test runs a single Dag run locally, which is useful for testing your entire Dag. Unlike airflow tasks test, it creates a real Dag run and records task state in the metadata database, so it needs an initialized database and a Dag that Airflow can serialize from your Dags folder. See [Testing Dags with dag.test()](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/debug.html#concepts-debugging).

## What’s Next?

That’s a wrap! You’ve successfully written and tested your first Airflow pipeline. As you continue your journey, consider merging your code into a repository with a Scheduler running against it, which will allow your Dag to be triggered and executed daily.

Here are a few suggestions for your next steps:

See also
- Continue to the next step of the tutorial: [Pythonic Dags with the TaskFlow API](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md)
- Explore the [Core Concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html) section for detailed explanation of Airflow concepts such as Dags, Tasks, Operators, and more.
