---
title: "FAQ: How to prevent API server memory growth?"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/faq.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use FAQ: How to prevent API server memory growth?."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-8.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-10.md
---

# FAQ

> Source: https://airflow.apache.org/docs/apache-airflow/stable/faq.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FAQ: How to prevent API server memory growth?.

## How to prevent API server memory growth?

The API server caches serialized Dag objects in memory. Over time, as Dag versions accumulate (see Why does my Dag version keep increasing?), this cache grows and can consume several gigabytes of memory.

There are two complementary approaches:

1. Dag cache eviction (available since Airflow 3.2.2)

The API server can evict cached serialized Dag versions by size, by age, or both. Configure this in the [api] section:

```
[api]
dag_cache_size = 64    ; max cached versions (0 = no size limit)
dag_cache_ttl = 3600   ; seconds before a cached entry expires (0 = no TTL)

```

dag_cache_size is the only hard ceiling on memory. An entry’s TTL is refreshed only when the entry is checked against the database after [core] min_serialized_dag_update_interval, not on every request. With a shorter TTL, even frequently requested entries can expire and reload between checks. Setting both options to 0 disables eviction, so the API server retains every deserialized Dag it loads until restart, matching the behavior before 3.2.2.

The cache is keyed by Dag version ID. After a Dag is updated, the API server may serve the previous version until the cached entry expires (controlled by dag_cache_ttl).

See [dag_cache_size](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-api-dag-cache-size) and [dag_cache_ttl](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-api-dag-cache-ttl) for the full configuration reference. The scheduler has the same pair of options under [scheduler] (see How to prevent scheduler memory growth?).

2. Gunicorn with rolling worker restarts (available since Airflow 3.2.0)

Gunicorn periodically recycles worker processes, releasing all accumulated memory. It also uses preload + fork, so workers share read-only memory pages via copy-on-write, reducing overall memory usage by 40-50% compared to uvicorn’s multiprocess mode.

To enable gunicorn with worker recycling:

## How to prevent API server memory growth? (cont. 1)

```
[api]
server_type = gunicorn
# Restart each worker every 12 hours (43200 seconds)
worker_refresh_interval = 43200
worker_refresh_batch_size = 1

```

This requires the apache-airflow-core[gunicorn] extra to be installed.

See [server_type](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-api-server-type), [worker_refresh_interval](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-api-worker-refresh-interval), and [worker_refresh_batch_size](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-api-worker-refresh-batch-size) for the full configuration reference.

Note

Worker recycling handles memory growth from any source, not just the Dag cache. For production deployments, using both cache eviction and gunicorn worker recycling provides the best results.
