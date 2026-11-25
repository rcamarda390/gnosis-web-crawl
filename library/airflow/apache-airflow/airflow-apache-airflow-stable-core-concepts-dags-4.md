---
title: "Dags: The Dag decorator"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags: The Dag decorator."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-5.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags: The Dag decorator.

## The Dag decorator

Added in version 2.0.

As well as the more traditional ways of declaring a single Dag using a context manager or the Dag() constructor, you can also decorate a function with @dag to turn it into a Dag generator function:

airflow/example_dags/example_dag_decorator.py

## The Dag decorator (cont. 1)

```
from typing import TYPE_CHECKING, Any

import httpx2
import pendulum

from airflow.providers.standard.operators.bash import BashOperator
from airflow.sdk import BaseOperator, dag, task

if TYPE_CHECKING:
    from airflow.sdk import Context

class GetRequestOperator(BaseOperator):
    """Custom operator to send GET request to provided url"""

    template_fields = ("url",)

    def __init__(self, *, url: str, **kwargs):
        super().__init__(**kwargs)
        self.url = url

    def execute(self, context: Context):
        return httpx2.get(self.url).json()

@dag(
    schedule=None,
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    tags=["example"],
)
def example_dag_decorator(url: str = "https://httpbingo.org/get"):
    """
    DAG to get IP address and echo it via BashOperator.

    :param url: URL to get IP address from. Defaults to "https://httpbingo.org/get".
    """
    get_ip = GetRequestOperator(task_id="get_ip", url=url)

    @task
    def get_external_ip(raw_json: dict[str, Any]) -> str:
        external_ip = raw_json["origin"]
        try:
            return str(ipaddress.ip_address(external_ip))
        except ValueError:
            raise ValueError(f"Invalid IP address: '{external_ip}'.")

    external_ip = get_external_ip(get_ip.output)

    # Pass the value to the command through the environment rather than formatting it into the
    # command text, so the shell never interprets it as part of the command.
    BashOperator(
        task_id="echo_ip_info",
        bash_command='echo "Seems like today your server executing Airflow is connected from IP $EXTERNAL_IP"',
        env={"EXTERNAL_IP": external_ip},
        append_env=True,
    )

example_dag = example_dag_decorator()

```

## The Dag decorator (cont. 2)

As well as being a new way of making Dags cleanly, the decorator also sets up any parameters you have in your function as Dag parameters, letting you [set those parameters when triggering the Dag](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html#dagrun-parameters). You can then access the parameters from Python code, or from {{ context.params }} inside a [Jinja template](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators.md).

Note

Airflow will only load Dags that appear in the top level of a Dag file. This means you cannot just declare a function with @dag - you must also call it at least once in your Dag file and assign it to a top-level object, as you can see in the example above.

## Control Flow

By default, a Dag will only run a Task when all the Tasks it depends on are successful. There are several ways of modifying this, however:
- Branching - select which Task to move onto based on a condition
- Trigger Rules - set the conditions under which a Dag will run a task
- [Setup and Teardown](https://airflow.apache.org/docs/apache-airflow/stable/howto/setup-and-teardown.html) - define setup and teardown relationships
- Latest Only - a special form of branching that only runs on Dags running against the present
- Depends On Past - tasks can depend on themselves from a previous run
