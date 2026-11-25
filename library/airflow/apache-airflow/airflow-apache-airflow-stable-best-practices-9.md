---
title: "Best Practices: Dag Loader Test"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Dag Loader Test."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-8.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-10.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Dag Loader Test.

## Dag Loader Test

This test should ensure that your Dag does not contain a piece of code that raises error while loading. No additional code needs to be written by the user to run this test.

```
python your-dag-file.py

```

Running the above command without any error ensures your Dag does not contain any uninstalled dependency, syntax errors, etc. Make sure that you load your Dag in an environment that corresponds to your scheduler environment - with the same dependencies, environment variables, common code referred from the Dag.

This is also a great way to check if your Dag loads faster after an optimization, if you want to attempt to optimize Dag loading time. Simply run the Dag and measure the time it takes, but again you have to make sure your Dag runs with the same dependencies, environment variables, common code.

There are many ways to measure the time of processing, one of them in Linux environment is to use built-in time command. Make sure to run it several times in succession to account for caching effects. Compare the results before and after the optimization (in the same conditions - using the same machine, environment etc.) in order to assess the impact of the optimization.

```
time python airflow/example_dags/example_python_operator.py

```

Result:

```
real    0m0.699s
user    0m0.590s
sys     0m0.108s

```

The important metrics is the “real time” - which tells you how long time it took to process the Dag. Note that when loading the file this way, you are starting a new interpreter so there is an initial loading time that is not present when Airflow parses the Dag. You can assess the time of initialization by running:

```
time python -c ''

```

Result:

```
real    0m0.073s
user    0m0.037s
sys     0m0.039s

```

In this case the initial interpreter startup time is ~ 0.07s which is about 10% of time needed to parse the example_python_operator.py above so the actual parsing time is about ~ 0.62 s for the example Dag.

## Dag Loader Test (cont. 1)

You can look into [Testing a Dag](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals.md) for details on how to test individual operators.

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
