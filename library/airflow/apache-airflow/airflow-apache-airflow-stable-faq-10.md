---
title: "FAQ: How to prevent scheduler memory growth?"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/faq.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use FAQ: How to prevent scheduler memory growth?."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-9.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-11.md
---

# FAQ

> Source: https://airflow.apache.org/docs/apache-airflow/stable/faq.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FAQ: How to prevent scheduler memory growth?.

## How to prevent scheduler memory growth?

The scheduler caches deserialized Dag objects. Airflow 3.3.2 capped this cache at 512 Dag versions to prevent memory from growing with every version the scheduler had ever seen (see Why does my Dag version keep increasing?). Starting in Airflow 3.4.0, you can adjust that size limit and optionally add time-based eviction in the [scheduler] section:

```
[scheduler]
dag_cache_size = 512   ; max cached versions, evicting least recently used
dag_cache_ttl = 0      ; seconds before an idle cached entry expires (0 = no TTL)

```

The defaults cap the cache at 512 Dag versions and evict the least recently used one beyond that, so memory cannot grow with the number of versions the scheduler has ever seen. The scheduler reaches the cache through the Dag version of each active Dag run, so its working set is the versions with runs in flight; 512 is meant to sit above that for a typical deployment.

If the scheduler is still OOM killed, lower dag_cache_size. Raise it if you have more Dag versions with runs in flight than the limit, since a limit below the working set evicts versions that are still being scheduled and costs a database fetch and a deserialization on the next loop — watch scheduler.dag_bag.cache_miss to tell the two apart. Setting dag_cache_size = 0 switches to no size limit, leaving eviction to dag_cache_ttl, which bounds memory by the concurrently active set rather than outright: each re-check resets an entry’s expiry, so a TTL reclaims a version only once its runs finish and it stops being requested. Setting both to 0 disables eviction, so the scheduler retains every deserialized Dag it loads until restart, matching the behavior before 3.3.2.

## How to prevent scheduler memory growth? (cont. 1)

Neither option affects how quickly the scheduler picks up a Dag change. A Dag update that creates a new version is seen immediately, because the new version is a different cache key. A version rewritten in place is re-checked against its current hash once [min_serialized_dag_update_interval](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-min-serialized-dag-update-interval) has elapsed since the entry was last validated, so that option, not dag_cache_ttl, bounds how long a rewritten version can be served stale. The same applies to the API server.

See [dag_cache_size](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-dag-cache-size) and [dag_cache_ttl](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-scheduler-dag-cache-ttl) for the full configuration reference.

## MySQL and MySQL variant Databases

### What does “MySQL Server has gone away” mean?

You may occasionally experience OperationalError with the message “MySQL Server has gone away”. This is due to the connection pool keeping connections open too long and you are given an old connection that has expired. To ensure a valid connection, you can set [sql_alchemy_pool_recycle](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-database-sql-alchemy-pool-recycle) to ensure connections are invalidated after that many seconds and new ones are created.

### Does Airflow support extended ASCII or unicode characters?

If you intend to use extended ASCII or Unicode characters in Airflow, you have to provide a proper connection string to the MySQL database since they define charset explicitly.

```
sql_alchemy_conn = mysql://airflow@localhost:3306/airflow?charset=utf8

```

You will experience UnicodeDecodeError thrown by WTForms templating and other Airflow modules like below.

```
'ascii' codec can't decode byte 0xae in position 506: ordinal not in range(128)

```

### How to fix Exception: Global variable explicit_defaults_for_timestamp needs to be on (1)?

This means explicit_defaults_for_timestamp is disabled in your mysql server and you need to enable it by:
1. Set explicit_defaults_for_timestamp = 1 under the mysqld section in your my.cnf file.
1. Restart the Mysql server.
