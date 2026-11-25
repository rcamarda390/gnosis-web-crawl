---
title: "Best Practices: Metadata DB maintenance"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Metadata DB maintenance."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-10.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-12.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Metadata DB maintenance.

## Metadata DB maintenance

Over time, the metadata database will increase its storage footprint as more Dag and task runs and event logs accumulate.

You can use the Airflow CLI to purge old data with the command airflow db clean.

See [db clean usage](https://airflow.apache.org/docs/apache-airflow/stable/howto/usage-cli.html#cli-db-clean) for more details.

## Backup your database

It’s always a wise idea to backup the metadata database before undertaking any operation modifying the database.

## Disable the scheduler

You might consider disabling the Airflow cluster while you perform such maintenance.

One way to do so would be to set the param [scheduler] > use_job_schedule to False and wait for any running Dags to complete; after this no new Dag runs will be created unless externally triggered.

A better way (though it’s a bit more manual) is to use the dags pause command. You’ll need to keep track of the Dags that are paused before you begin this operation so that you know which ones to unpause after maintenance is complete. First run airflow dags list and store the list of unpaused Dags. Then use this same list to run both dags pause for each Dag prior to maintenance, and dags unpause after. A benefit of this is you can try un-pausing just one or two Dags (perhaps dedicated test Dags) after the upgrade to make sure things are working before turning everything back on.

## Add “integration test” Dags

It can be helpful to add a couple “integration test” Dags that use all the common services in your ecosystem (e.g. S3, Snowflake, Vault) but with test resources or “dev” accounts. These test Dags can be the ones you turn on first after an upgrade, because if they fail, it doesn’t matter and you can revert to your backup without negative consequences. However, if they succeed, they should prove that your cluster is able to run tasks with the libraries and services that you need to use.

For example, if you use an external secrets backend, make sure you have a task that retrieves a connection. If you use KubernetesPodOperator, add a task that runs sleep 30; echo "hello". If you need to write to s3, do so in a test task. And if you need to access a database, add a task that does select 1 from the server.

## Prune data before upgrading

Some database migrations can be time-consuming. If your metadata database is very large, consider pruning some of the old data with the [db clean](https://airflow.apache.org/docs/apache-airflow/stable/howto/usage-cli.html#cli-db-clean) command prior to performing the upgrade. Use with caution.

## Handling conflicting/complex Python dependencies

Airflow has many Python dependencies and sometimes the Airflow dependencies are conflicting with dependencies that your task code expects. Since - by default - Airflow environment is just a single set of Python dependencies and single Python environment, often there might also be cases that some of your tasks require different dependencies than other tasks and the dependencies basically conflict between those tasks.

If you are using pre-defined Airflow Operators to talk to external services, there is not much choice, but usually those operators will have dependencies that are not conflicting with basic Airflow dependencies. Airflow uses constraints mechanism which means that you have a “fixed” set of dependencies that the community guarantees that Airflow can be installed with (including all community providers) without triggering conflicts. However, you can upgrade the providers independently and their constraints do not limit you, so the chance of a conflicting dependency is lower (you still have to test those dependencies). Therefore, when you are using pre-defined operators, chance is that you will have little, to no problems with conflicting dependencies.

However, when you are approaching Airflow in a more “modern way”, where you use TaskFlow Api and most of your operators are written using custom python code, or when you want to write your own Custom Operator, you might get to the point where the dependencies required by the custom code of yours are conflicting with those of Airflow, or even that dependencies of several of your Custom Operators introduce conflicts between themselves.
