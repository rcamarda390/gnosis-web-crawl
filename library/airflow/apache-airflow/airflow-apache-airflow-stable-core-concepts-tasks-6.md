---
title: "Tasks: Reusable policies"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Tasks: Reusable policies."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-5.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-7.md
---

# Tasks

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tasks: Reusable policies.

## Reusable policies

Define a policy once and share it across DAGs via default_args or a shared module:

airflow/example_dags/example_retry_policy.py

```
# policies.py -- import in any DAG
STANDARD_RETRY_POLICY = ExceptionRetryPolicy(
    rules=[
        RetryRule(exception="requests.exceptions.HTTPError", action=RetryAction.FAIL),
        RetryRule(exception="requests.exceptions.ConnectionError", retry_delay=timedelta(seconds=10)),
    ],
)

```

## Mapped tasks

Policies work with task mapping. The policy applies per mapped task instance – if instance 2 of 10 hits FAIL, the other 9 continue independently. Using STANDARD_RETRY_POLICY from the previous example:

```
from airflow.sdk import task

@task(retry_policy=STANDARD_RETRY_POLICY)
def my_mapped_task(input): ...

my_mapped_task.expand(input=[1, 2, 3])

```

For a classic operator, pass the policy to .partial():

```
from airflow.providers.standard.operators.bash import BashOperator

BashOperator.partial(task_id="run", retry_policy=STANDARD_RETRY_POLICY).expand(
    bash_command=["echo 1", "echo 2", "echo 3"],
)

```

The policy is set once on the task, in @task(...) or .partial(); all mapped instances share one policy. Per-index variation is not supported on .expand(), but the policy’s evaluate() method receives the exception, try_number, and full context, so per-index branching can be done inside the policy if needed.

## Chaining policies

Added in version 3.4.0.

ChainRetryPolicy consults policies in order. The first RETRY, FAIL, or RESCHEDULE wins; a policy that returns DEFAULT has nothing to add and the next one is asked. When every policy returns DEFAULT, the task’s own retries and retry_delay apply. Every policy sees the original task exception.

airflow/example_dags/example_retry_policy.py

```
# Cheap, deterministic rules first, so a slower policy (a model-backed one from a provider,
# in practice; a second rule set stands in for it here) only sees what they did not settle.
# The last rung is the floor for when that policy has no answer.
CHAINED_RETRY_POLICY = ChainRetryPolicy(
    [
        ExceptionRetryPolicy(
            rules=[RetryRule(exception="google.auth.exceptions.RefreshError", action=RetryAction.FAIL)],
        ),
        STANDARD_RETRY_POLICY,
        ExceptionRetryPolicy(
            rules=[
                RetryRule(exception=TimeoutError, retry_delay=timedelta(minutes=2), reason="timeout floor")
            ],
        ),
    ]
)

```

This is how to put a cheap, deterministic policy in front of a slow or costly one, or to give a policy that can fail on its own (one that calls a model, for instance) a deterministic floor behind it. The policies need not know about each other, and they can come from different packages.

Two consequences of “DEFAULT means next” to keep in mind:
- A RetryRule with action=RetryAction.DEFAULT passes control on rather than ending the chain. Its retry_delay is dropped, as it is on any DEFAULT.
- An ExceptionRetryPolicy with default=RetryAction.FAIL fails every exception its rules do not match, so it ends the chain wherever it sits.

## Chaining policies (cont. 1)

A policy that raises an ordinary exception, or returns something other than a RetryDecision, is logged and treated as DEFAULT, so one broken policy does not take the rules after it down with it. The winning decision’s reason names the policy that decided and then what the earlier ones said, for example HTTPStatusRetryPolicy: HTTP 404 (after ExceptionRetryPolicy: no decision). A decision with no reason of its own shows its action instead, such as HTTPStatusRetryPolicy: retry. That string is the task’s retry_reason on a FAIL as well as a RETRY; when no policy decided, it appears only in the task log as the Retry policy decision line.
