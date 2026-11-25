---
title: "FAQ: When there are a lot (>1000) of Dag files, how to speed up parsing of new files?"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/faq.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use FAQ: When there are a lot (>1000) of Dag files, how to speed up parsing of new files?."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-4.md
---

# FAQ

> Source: https://airflow.apache.org/docs/apache-airflow/stable/faq.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FAQ: When there are a lot (>1000) of Dag files, how to speed up parsing of new files?.

## When there are a lot (>1000) of Dag files, how to speed up parsing of new files?

Change the [file_parsing_sort_mode](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-dag-processor-file-parsing-sort-mode) to modified_time, raise the [min_file_process_interval](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-dag-processor-min-file-process-interval) to 600 (10 minutes), 6000 (100 minutes) or a higher value.

The Dag parser will skip the min_file_process_interval check if a file is recently modified.

This might not work for case where the Dag is imported/created from a separate file. Example: dag_file.py that imports dag_loader.py where the actual logic of the Dag file is as shown below. In this case if dag_loader.py is updated but dag_file.py is not updated, the changes won’t be reflected until min_file_process_interval is reached since Dag Parser will look for modified time for dag_file.py file.

dag_file.py

```
 from dag_loader import create_dag

 globals()[dag.dag_id] = create_dag(dag_id, schedule, dag_number, default_args)

```

dag_loader.py

```
 from airflow.sdk import DAG, task

 import pendulum

 def create_dag(dag_id, schedule, dag_number, default_args):
     dag = DAG(
         dag_id,
         schedule=schedule,
         default_args=default_args,
         start_date=pendulum.datetime(2021, 9, 13, tz="UTC"),
     )

     with dag:

         @task()
         def hello_world():
             print("Hello World")
             print(f"This is Dag: {dag_number}")

         hello_world()

     return dag

```

## What to do if you see disappearing Dags on UI?

There are several reasons why Dags might disappear from the UI. Common causes include:
- Total parsing of all Dags is too long - If parsing takes longer than [dagbag_import_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-dagbag-import-timeout), files may not be processed completely. This often occurs when Dags don’t follow [Dag writing best practices](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md) like:
  - Excessive top-level code execution
  - External system calls during parsing
  - Complex dynamic Dag generation
- Inconsistent dynamic Dag generation - Dags created through [dynamic generation](https://airflow.apache.org/docs/apache-airflow/stable/howto/dynamic-dag-generation.html) must produce stable Dag IDs across parses. Verify consistency by running python your_dag_file.py repeatedly.
- File processing configuration issues - A certain combination of parameters may lead to scenarios which certain Dags are less likely to be processed at each loop. Check these parameters:
  - [file_parsing_sort_mode](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-dag-processor-file-parsing-sort-mode) - Ensure sorting method matches your sync strategy
  - [parsing_processes](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-dag-processor-parsing-processes) - Number of parallel parsers
  - [parsing_cleanup_interval](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-parsing-cleanup-interval) - Controls stale Dag cleanup frequency
- File synchronization problems - Common with git-sync setups:
  - Symbolic link swapping delays
  - Permission changes during sync
  - mtime preservation issues
- Time synchronization issues - Ensure all nodes (database, schedulers, workers) use NTP with <1s clock drift.
