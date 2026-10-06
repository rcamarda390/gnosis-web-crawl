---
title: "Best Practices: Staging environment"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-10-06
verified_against: "airflow.apache.org stable Needs verification 2026-10-06"
task: "Use Best Practices: Staging environment."
relates_to: ["airflow-apache-airflow-stable-best-practices", "airflow-apache-airflow-stable-best-practices-9", "airflow-apache-airflow-stable-best-practices-11"]
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Best Practices: Staging environment.

## Staging environment

If possible, keep a staging environment to test the complete Dag run before deploying in the production. Make sure your Dag is parameterized to change the variables, e.g., the output path of S3 operation or the database used to read the configuration. Do not hard code values inside the Dag and then change them manually according to the environment.

You can use environment variables to parameterize the Dag.

```
import os

dest = os.environ.get("MY_DAG_DEST_PATH", "s3://default-target/path/")

```

## Mocking variables and connections

When you write tests for code that uses variables or a connection, you must ensure that they exist when you run the tests. The obvious solution is to save these objects to the database so they can be read while your code is executing. However, reading and writing objects to the database are burdened with additional time overhead. In order to speed up the test execution, it is worth simulating the existence of these objects without saving them to the database. For this, you can create environment variables with mocking [os.environ](https://docs.python.org/3/library/os.html#os.environ) using unittest.mock.patch.dict().

For variable, use [AIRFLOW_VAR_{KEY}](cli-and-env-variables-ref.html#envvar-AIRFLOW_VAR_-KEY).

```
with mock.patch.dict("os.environ", AIRFLOW_VAR_KEY="env-value"):
    assert "env-value" == Variable.get("key")

```

For connection, use [AIRFLOW_CONN_{CONN_ID}](cli-and-env-variables-ref.html#envvar-AIRFLOW_CONN_-CONN_ID).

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

## Metadata DB maintenance

Over time, the metadata database will increase its storage footprint as more Dag and task runs and event logs accumulate.

You can use the Airflow CLI to purge old data with the command airflow db clean.

See [db clean usage](howto/usage-cli.html#cli-db-clean) for more details.

## Backup your database

It’s always a wise idea to backup the metadata database before undertaking any operation modifying the database.

## Disable the scheduler

You might consider disabling the Airflow cluster while you perform such maintenance.

One way to do so would be to set the param [scheduler] > use_job_schedule to False and wait for any running Dags to complete; after this no new Dag runs will be created unless externally triggered.

A better way (though it’s a bit more manual) is to use the dags pause command. You’ll need to keep track of the Dags that are paused before you begin this operation so that you know which ones to unpause after maintenance is complete. First run airflow dags list and store the list of unpaused Dags. Then use this same list to run both dags pause for each Dag prior to maintenance, and dags unpause after. A benefit of this is you can try un-pausing just one or two Dags (perhaps dedicated [test Dags](#integration-test-dags)) after the upgrade to make sure things are working before turning everything back on.

## Add “integration test” Dags

It can be helpful to add a couple “integration test” Dags that use all the common services in your ecosystem (e.g. S3, Snowflake, Vault) but with test resources or “dev” accounts. These test Dags can be the ones you turn on first after an upgrade, because if they fail, it doesn’t matter and you can revert to your backup without negative consequences. However, if they succeed, they should prove that your cluster is able to run tasks with the libraries and services that you need to use.

For example, if you use an external secrets backend, make sure you have a task that retrieves a connection. If you use KubernetesPodOperator, add a task that runs sleep 30; echo "hello". If you need to write to s3, do so in a test task. And if you need to access a database, add a task that does select 1 from the server.
