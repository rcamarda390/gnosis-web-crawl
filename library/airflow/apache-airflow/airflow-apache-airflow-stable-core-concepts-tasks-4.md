---
title: "Tasks: Retry Policies"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Tasks: Retry Policies."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-5.md
---

# Tasks

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tasks: Retry Policies.

## Retry Policies

By default, Airflow retries failed tasks with a fixed count and delay regardless of the error type. A retry policy lets you configure per-exception retry behaviour as a parameter on any task or operator, without modifying task code.

Define a policy with rules that map exception types to actions, then apply it to a task:

airflow/example_dags/example_retry_policy.py

```
from datetime import timedelta

from airflow.sdk import DAG, ChainRetryPolicy, ExceptionRetryPolicy, RetryAction, RetryRule, task

API_RETRY_POLICY = ExceptionRetryPolicy(
    rules=[
        RetryRule(
            exception="requests.exceptions.HTTPError",
            action=RetryAction.RETRY,
            retry_delay=timedelta(minutes=5),
            reason="Rate limit, backing off",
        ),
        RetryRule(
            exception="google.auth.exceptions.RefreshError",
            action=RetryAction.FAIL,
            reason="Auth failure, not retryable",
        ),
        RetryRule(
            exception="requests.exceptions.ConnectionError",
            action=RetryAction.RETRY,
            retry_delay=timedelta(seconds=30),
        ),
    ],
)

```

airflow/example_dags/example_retry_policy.py

```
with DAG(dag_id="example_retry_policy", tags=["example", "retry_policy"]):

    @task(retries=5, retry_delay=timedelta(minutes=1), retry_policy=API_RETRY_POLICY)
    def call_external_api():
        import requests

        response = requests.get("https://api.example.com/data")
        response.raise_for_status()
        return response.json()

    call_external_api()

```

## How it works

The policy runs in the task worker process (never the scheduler) between catching the exception and deciding the task’s next state. A decision that has a reason is logged in the task logs as Retry policy decision action=<action> reason=<reason>. A matching RetryRule always gives one (its reason, or Matched rule for <exception type>), and so does ChainRetryPolicy. When no rule matches, or a custom policy returns a decision without a reason, no line is logged.

When a task fails, the policy evaluates the exception and returns one of four actions:
- RETRY – retry the task, optionally with a custom delay that overrides retry_delay. The retry is still subject to the task’s retries count – a policy can fail earlier but cannot extend past the configured maximum.
- FAIL – fail immediately, skipping any remaining retries.
- RESCHEDULE – run the task again later without using a retry, within bounds the policy sets. See Rescheduling without using a retry.
- DEFAULT – fall through to the standard retry logic (retries count and retry_delay).

Rules are evaluated in order; the first matching rule wins. If no rule matches, the policy returns DEFAULT (standard retry behaviour).

## Exception matching

Exception types can be specified as Python classes or dotted import path strings (e.g. "requests.exceptions.HTTPError"). String paths are validated at DAG parse time – a path without a dot raises ValueError immediately, and unresolvable paths produce a warning.

By default, rules use isinstance matching, so a rule for OSError also matches ConnectionError (a subclass). Set match_subclasses=False for exact type matching:

```
RetryRule(exception=OSError, match_subclasses=False)  # only OSError, not subclasses

```

## Composition with existing parameters

|  Parameter |   Behaviour when retry_policy is set |
|  retries |   Still the maximum retry count. Policy can fail earlier but not exceed it. A reschedule leaves the retry count unchanged. |
|  retry_delay / retry_exponential_backoff / max_retry_delay |   Used when the policy returns DEFAULT or when RetryDecision.retry_delay is None. A reschedule without its own delay waits retry_delay, without backoff. |
|  on_retry_callback |   Fires on retries only, including policy-driven retries. |
|  AirflowFailException, AirflowSensorTimeout, AirflowTaskTerminated |   Always take precedence. The task fails without consulting the policy. |
