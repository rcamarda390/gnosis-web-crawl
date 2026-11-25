---
title: "Tasks: Custom retry policies"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Tasks: Custom retry policies."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-6.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-8.md
---

# Tasks

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tasks: Custom retry policies.

## Custom retry policies

For advanced cases, subclass RetryPolicy and implement evaluate(). Subclassing is the right choice when you need to inspect exception attributes (status codes, response headers, payloads) that the declarative ExceptionRetryPolicy rules cannot capture. The method receives the exception, try number, max tries, and the full Airflow context (dag_run, params, etc.):

```
from datetime import timedelta

import requests

from airflow.sdk import RetryDecision, RetryPolicy

class HTTPStatusRetryPolicy(RetryPolicy):
    """Route retry decisions by HTTP status code, honouring Retry-After on 429s."""

    def evaluate(self, exception, try_number, max_tries, context=None):
        if isinstance(exception, requests.HTTPError) and exception.response is not None:
            status = exception.response.status_code
            if status == 429:  # rate limited -- honour Retry-After header
                retry_after = int(exception.response.headers.get("Retry-After", 60))
                return RetryDecision.retry(delay=timedelta(seconds=retry_after))
            if 500 <= status < 600:  # server error -- worth retrying
                return RetryDecision.retry()
            if 400 <= status < 500:  # client error -- not retryable
                return RetryDecision.fail(reason=f"HTTP {status}")
        return RetryDecision.default()

```

A second pattern uses the run context to make decisions based on how the DAG was triggered:

```
from airflow.sdk import RetryDecision, RetryPolicy

class BackfillAwareRetryPolicy(RetryPolicy):
    """Fail fast during backfills so historical errors surface immediately."""

    def evaluate(self, exception, try_number, max_tries, context=None):
        if context and context["dag_run"].run_type == "backfill":
            return RetryDecision.fail(reason="Backfill run -- not retrying")
        return RetryDecision.default()

```

## Custom retry policies (cont. 1)

A retry policy only decides whether and when a task gets another attempt. It receives the full run context, so it can inspect checkpointed progress through context["task_state_store"] when making that decision, but it never persists or restores that progress itself – resuming from a checkpoint is the task’s own work. For a task that also needs to resume from where it left off, pair a retry policy with the task state store described in [Retry policies and durable execution](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/resumable-tasks.html#concepts-resumable-tasks-retry-policies).
