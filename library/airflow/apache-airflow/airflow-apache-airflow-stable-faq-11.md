---
title: "FAQ: Connections"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/faq.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use FAQ: Connections."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-10.md
---

# FAQ

> Source: https://airflow.apache.org/docs/apache-airflow/stable/faq.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FAQ: Connections.

## Connections

### How can I test a connection or use a Canary Dag?

For security reasons, the test connection functionality is disabled by default across the Airflow UI, API and CLI. This can be modified by setting [test_connection](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-test-connection).

You can utilize a Dag to regularly test connections. This is referred to as a “Canary Dag” and can detect and alert on failures in external systems that your Dags depend on. You can create a simple Dag that tests connections such as the following Airflow 3 example:

```
from airflow.sdk import DAG, task

with DAG(dag_id="canary", schedule="@daily", doc_md="Canary Dag to regularly test connections to systems."):

    @task(doc_md="Test a connection by its Connection ID.")
    def test_connection(conn_id):
        from airflow.hooks.base import BaseHook

        ok, status = BaseHook.get_hook(conn_id=conn_id).test_connection()
        if ok:
            return status
        raise RuntimeError(status)

    for conn_id in [
        # Add more connections here to create tasks to test them.
        "aws_default",
    ]:
        test_connection.override(task_id="test_" + conn_id)(conn_id)

```
