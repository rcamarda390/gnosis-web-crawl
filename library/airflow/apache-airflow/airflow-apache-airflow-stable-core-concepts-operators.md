---
title: "Operators"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Operators."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators-2.md
---

# Operators

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Operators.

An Operator is conceptually a template for a predefined [Task](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md), that you can just define declaratively inside your Dag:

```
with DAG("my-dag") as dag:
    ping = HttpOperator(endpoint="http://example.com/update/")
    email = EmailOperator(to="admin@example.com", subject="Update complete")

    ping >> email

```

Airflow has a very extensive set of operators available, with some built-in to the core or pre-installed providers. Some popular operators from core include:
- [BashOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/bash/index.html#airflow.providers.standard.operators.bash.BashOperator) - executes a bash command
- [PythonOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/python/index.html#airflow.providers.standard.operators.python.PythonOperator) - calls an arbitrary Python function
- Use the @task decorator to execute an arbitrary Python function. It doesn’t support rendering jinja templates passed as arguments.

Note

The @task decorator is the Taskflow equivalent of [PythonOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/python/index.html#airflow.providers.standard.operators.python.PythonOperator) to execute Python callables with no template rendering in its arguments.

For a list of all core operators, see: [Core Operators and Hooks Reference](https://airflow.apache.org/docs/apache-airflow/stable/operators-and-hooks-ref.html).

## Operators (continued 1)

If the operator you need isn’t installed with Airflow by default, you can probably find it as part of our huge set of community [providers](https://airflow.apache.org/docs/apache-airflow-providers/index.html). Some popular operators from here include:
- [EmailOperator](https://airflow.apache.org/docs/apache-airflow-providers-smtp/stable/_api/airflow/providers/smtp/operators/smtp/index.html#airflow.providers.smtp.operators.smtp.EmailOperator)
- [HttpOperator](https://airflow.apache.org/docs/apache-airflow-providers-http/stable/_api/airflow/providers/http/operators/http/index.html#airflow.providers.http.operators.http.HttpOperator)
- [SQLExecuteQueryOperator](https://airflow.apache.org/docs/apache-airflow-providers-common-sql/stable/_api/airflow/providers/common/sql/operators/sql/index.html#airflow.providers.common.sql.operators.sql.SQLExecuteQueryOperator)
- [DockerOperator](https://airflow.apache.org/docs/apache-airflow-providers-docker/stable/_api/airflow/providers/docker/operators/docker/index.html#airflow.providers.docker.operators.docker.DockerOperator)
- [HiveOperator](https://airflow.apache.org/docs/apache-airflow-providers-apache-hive/stable/_api/airflow/providers/apache/hive/operators/hive/index.html#airflow.providers.apache.hive.operators.hive.HiveOperator)
- [S3FileTransformOperator](https://airflow.apache.org/docs/apache-airflow-providers-amazon/stable/_api/airflow/providers/amazon/aws/operators/s3/index.html#airflow.providers.amazon.aws.operators.s3.S3FileTransformOperator)
- [PrestoToMySqlOperator](https://airflow.apache.org/docs/apache-airflow-providers-mysql/stable/_api/airflow/providers/mysql/transfers/presto_to_mysql/index.html#airflow.providers.mysql.transfers.presto_to_mysql.PrestoToMySqlOperator)
- [SlackAPIOperator](https://airflow.apache.org/docs/apache-airflow-providers-slack/stable/_api/airflow/providers/slack/operators/slack/index.html#airflow.providers.slack.operators.slack.SlackAPIOperator)

But there are many, many more - you can see the full list of all community-managed operators, hooks, sensors and transfers in our [providers packages](https://airflow.apache.org/docs/apache-airflow-providers/operators-and-hooks-ref/index.html) documentation.

Note

## Operators (continued 2)

Inside Airflow’s code, we often mix the concepts of [Tasks](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md) and Operators, and they are mostly interchangeable. However, when we talk about a Task, we mean the generic “unit of execution” of a Dag; when we talk about an Operator, we mean a reusable, pre-made Task template whose logic is all done for you and that just needs some arguments.
