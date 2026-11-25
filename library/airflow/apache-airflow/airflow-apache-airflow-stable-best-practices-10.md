---
title: "Best Practices: Unit tests (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Unit tests (cont. 1)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-9.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-11.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Unit tests (cont. 1).

## Unit tests (cont. 1)

```
op.render_template_fields(context={"ds": "2021-09-13"})
assert op.prefix == "s3://bucket/2021-09-13"

```

For a deferrable operator, assert that it defers with the trigger you expect, then drive the resume path directly:

```
from airflow.sdk.exceptions import TaskDeferred

def test_my_custom_operator_defers():
    op = MyCustomOperator(task_id="my_custom_operator_task", deferrable=True)

    with pytest.raises(TaskDeferred) as exc:
        op.execute(context={})
    assert isinstance(exc.value.trigger, MyCustomTrigger)

    # Drive the method the trigger resumes into.
    getattr(op, exc.value.method_name)(context={}, event={"status": "success"})

```

Note

TaskInstance.run() and TaskInstance.render_templates() were removed in Airflow 3.2 — TaskInstance has been an internal class since Airflow 3.0. Replace ti.run() with op.execute(context) and ti.render_templates(context) with op.render_template_fields(context) as shown above.

To exercise a whole Dag run rather than a single operator, see [Testing Dags with dag.test()](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/debug.html#concepts-debugging). That is an integration test: it needs a metadata database and a Dag that Airflow can serialize, so it is not a substitute for the unit tests above.

## Self-Checks

You can also implement checks in a Dag to make sure the tasks are producing the results as expected. As an example, if you have a task that pushes data to S3, you can implement a check in the downstream task. For example, the check could make sure that the partition is created in S3 and perform some simple checks to determine if the data is correct.

Similarly, if you have a task that starts a microservice in Kubernetes or Mesos, you should check if the service has started or not using [airflow.providers.http.sensors.http.HttpSensor](https://airflow.apache.org/docs/apache-airflow-providers-http/stable/_api/airflow/providers/http/sensors/http/index.html#airflow.providers.http.sensors.http.HttpSensor).

```
task = PushToS3(...)
check = S3KeySensor(
    task_id="check_parquet_exists",
    bucket_key="s3://bucket/key/foo.parquet",
    poke_interval=0,
    timeout=0,
)
task >> check

```

## Staging environment

If possible, keep a staging environment to test the complete Dag run before deploying in the production. Make sure your Dag is parameterized to change the variables, e.g., the output path of S3 operation or the database used to read the configuration. Do not hard code values inside the Dag and then change them manually according to the environment.

You can use environment variables to parameterize the Dag.

```
import os

dest = os.environ.get("MY_DAG_DEST_PATH", "s3://default-target/path/")

```

## Mocking variables and connections

When you write tests for code that uses variables or a connection, you must ensure that they exist when you run the tests. The obvious solution is to save these objects to the database so they can be read while your code is executing. However, reading and writing objects to the database are burdened with additional time overhead. In order to speed up the test execution, it is worth simulating the existence of these objects without saving them to the database. For this, you can create environment variables with mocking [os.environ](by-subject/python/3/python-3-library-os.md) using unittest.mock.patch.dict().

For variable, use [AIRFLOW_VAR_{KEY}](https://airflow.apache.org/docs/apache-airflow/stable/cli-and-env-variables-ref.html#envvar-AIRFLOW_VAR_-KEY).

```
with mock.patch.dict("os.environ", AIRFLOW_VAR_KEY="env-value"):
    assert "env-value" == Variable.get("key")

```

For connection, use [AIRFLOW_CONN_{CONN_ID}](https://airflow.apache.org/docs/apache-airflow/stable/cli-and-env-variables-ref.html#envvar-AIRFLOW_CONN_-CONN_ID).

```
from airflow.sdk import Connection

conn = Connection(
    conn_type="gcpssh",
    login="cat",
    host="conn-host",
)
conn_uri = conn.get_uri()
with mock.patch.dict("os.environ", AIRFLOW_CONN_MY_CONN=conn_uri):
    assert "cat" == Connection.get("my_conn").login

```
