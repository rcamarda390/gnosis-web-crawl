---
title: "Best Practices: Unit tests"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-10-06
verified_against: "airflow.apache.org stable Needs verification 2026-10-06"
task: "Use Best Practices: Unit tests."
relates_to: ["airflow-apache-airflow-stable-best-practices", "airflow-apache-airflow-stable-best-practices-8", "airflow-apache-airflow-stable-best-practices-10"]
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Best Practices: Unit tests.

## Unit tests

Unit tests ensure that there is no incorrect code in your Dag. You can write unit tests for both your tasks and your Dag.

Unit test for loading a Dag:

```
import pytest

from airflow.dag_processing.dagbag import DagBag

@pytest.fixture()
def dagbag():
    return DagBag()

def test_dag_loaded(dagbag):
    dag = dagbag.get_dag(dag_id="hello_world")
    assert dagbag.import_errors == {}
    assert dag is not None
    assert len(dag.tasks) == 1

```

Unit test a Dag structure: This is an example test want to verify the structure of a code-generated Dag against a dict object

```
def assert_dag_dict_equal(source, dag):
    assert dag.task_dict.keys() == source.keys()
    for task_id, downstream_list in source.items():
        assert dag.has_task(task_id)
        task = dag.get_task(task_id)
        assert task.downstream_task_ids == set(downstream_list)

def test_dag():
    assert_dag_dict_equal(
        {
            "DummyInstruction_0": ["DummyInstruction_1"],
            "DummyInstruction_1": ["DummyInstruction_2"],
            "DummyInstruction_2": ["DummyInstruction_3"],
            "DummyInstruction_3": [],
        },
        dag,
    )

```

Unit test for custom operator:

To unit test an operator or a sensor, call it directly. You do not need a Dag run, a Dag, or a metadata database — instantiate the operator and call execute() with the context keys your code actually reads:

```
def test_my_custom_operator_execute():
    op = MyCustomOperator(task_id="my_custom_operator_task", prefix="s3://bucket/some/prefix")

    assert op.execute(context={}) == "expected return value"

```

For a sensor, call poke() and assert on the returned boolean:

```
def test_my_custom_sensor_poke():
    sensor = MyCustomSensor(task_id="my_custom_sensor_task", key="some-key")

    assert sensor.poke(context={}) is True

```

If your operator renders templated fields, render them before asserting:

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

To exercise a whole Dag run rather than a single operator, see [Testing Dags with dag.test()](core-concepts/debug.html#concepts-debugging). That is an integration test: it needs a metadata database and a Dag that Airflow can serialize, so it is not a substitute for the unit tests above.

## Self-Checks

You can also implement checks in a Dag to make sure the tasks are producing the results as expected. As an example, if you have a task that pushes data to S3, you can implement a check in the downstream task. For example, the check could make sure that the partition is created in S3 and perform some simple checks to determine if the data is correct.

Similarly, if you have a task that starts a microservice in Kubernetes or Mesos, you should check if the service has started or not using [airflow.providers.http.sensors.http.HttpSensor](/docs/apache-airflow-providers-http/stable/_api/airflow/providers/http/sensors/http/index.html#airflow.providers.http.sensors.http.HttpSensor).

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
