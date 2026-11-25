---
title: "Tasks: Rescheduling without using a retry"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Tasks: Rescheduling without using a retry."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-4.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-tasks-6.md
---

# Tasks

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/tasks.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tasks: Rescheduling without using a retry.

## Rescheduling without using a retry

Added in version 3.4.0.

Some failures mean “not yet” rather than “this went wrong”: the system the task drives is out of capacity, such as a Kubernetes namespace whose resource quota is full or a warehouse with no free slots. Retrying spends the task’s retries on waiting, so a real failure later has none left, and on_retry_callback fires every time.

RESCHEDULE puts the task in up_for_reschedule instead, the same state a sensor in mode="reschedule" uses between pokes. The try number and retries stay as they are, and it works with retries=0. Like a sensor’s reschedule, it counts as waiting rather than failing, so on_retry_callback, on_failure_callback, the on_task_instance_failed listener hook, email_on_retry and the ti_failures and operator_failures metrics wait until a bound is reached. The failure then goes through the standard retry logic, and they run as they would for any retry or failure.

airflow/example_dags/example_retry_policy.py

```

class WarehouseBusyError(Exception):
    """Raised by the task when the warehouse it submits queries to has no free slots."""

# Come back every 10 minutes while the warehouse is busy, for up to 4 hours, without using
# any of the task's retries. After 4 hours the standard retry logic takes over.
WAREHOUSE_RETRY_POLICY = ExceptionRetryPolicy(
    rules=[
        RetryRule(
            exception=WarehouseBusyError,
            action=RetryAction.RESCHEDULE,
            retry_delay=timedelta(minutes=10),
            reschedule_timeout=timedelta(hours=4),
            reason="Warehouse busy",
        ),
    ],
)

```

A RESCHEDULE always has a bound, so a rule matching a broad exception cannot loop forever:
- max_reschedules – how many times the try may be rescheduled.
- reschedule_timeout – how long after the first reschedule the try may keep being rescheduled.

## Rescheduling without using a retry (cont. 1)

Set either or both; a RetryRule or RetryDecision with RESCHEDULE and neither bound raises ValueError when it is created. For a RetryRule that is when the Dag is parsed. A custom policy creates its decision when the task fails, so there the error is logged and the task falls back to the standard retry logic, as it does for any policy that raises.

Both bounds count every reschedule of this try, including a sensor’s pokes, so a retry starts them afresh. Once a bound is reached, the failure goes through the standard retry logic, and the task’s retry_reason says which bound stopped it, for example Reschedule limit reached (reschedule_timeout=4:00:00): Warehouse busy. A RESCHEDULE that goes ahead writes its reason to the task log.

Use RESCHEDULE when an external system the task drives is not ready yet. The policy runs in the worker and sees only the exception the task raised, so a disruption of the Airflow worker itself, such as a preempted worker pod, follows the normal retry path.

Telling “out of capacity” apart from a real failure often needs more than the exception type. A custom policy can look at the exception itself; for example, a Kubernetes API rejection for a full namespace quota:

```
from datetime import timedelta

from kubernetes.client.exceptions import ApiException

from airflow.sdk import RetryDecision, RetryPolicy

class NamespaceQuotaPolicy(RetryPolicy):
    """Wait for quota to free up instead of spending retries on it."""

    def evaluate(self, exception, try_number, max_tries, context=None):
        if (
            isinstance(exception, ApiException)
            and exception.status == 403
            and "exceeded quota" in (exception.body or "")
        ):
            return RetryDecision.reschedule(
                timedelta(minutes=10),
                reschedule_timeout=timedelta(hours=4),
                reason="Namespace quota full",
            )
        return RetryDecision.default()

```
