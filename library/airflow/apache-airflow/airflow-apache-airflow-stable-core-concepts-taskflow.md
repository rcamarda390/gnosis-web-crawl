---
title: "TaskFlow"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/taskflow.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use TaskFlow."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-taskflow-2.md
---

# TaskFlow

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/taskflow.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use TaskFlow.

Added in version 2.0.

If you write most of your Dags using plain Python code rather than Operators, then the TaskFlow API will make it much easier to author clean Dags without extra boilerplate, all using the @task decorator.

TaskFlow takes care of moving inputs and outputs between your Tasks using XComs for you, as well as automatically calculating dependencies - when you call a TaskFlow function in your Dag file, rather than executing it, you will get an object representing the XCom for the result (an XComArg), that you can then use as inputs to downstream tasks or operators. For example:

```
from airflow.sdk import task
from airflow.providers.smtp.operators.smtp import EmailOperator

@task
def get_ip():
    return my_ip_service.get_main_ip()

@task(multiple_outputs=True)
def compose_email(external_ip):
    return {
        'subject':f'Server connected from {external_ip}',
        'body': f'Your server executing Airflow is connected from the external IP {external_ip}<br>'
    }

email_info = compose_email(get_ip())

EmailOperator(
    task_id='send_email_notification',
    to='example@example.com',
    subject=email_info['subject'],
    html_content=email_info['body']
)

```

Here, there are three tasks - get_ip, compose_email, and send_email_notification.

The first two are declared using TaskFlow, and automatically pass the return value of get_ip into compose_email, not only linking the XCom across, but automatically declaring that compose_email is downstream of get_ip.

send_email_notification is a more traditional Operator, but even it can use the return value of compose_email to set its parameters, and again, automatically work out that it must be downstream of compose_email.

You can also use a plain value or variable to call a TaskFlow function - for example, this will work as you expect (but, of course, won’t run the code inside the task until the Dag is executed - the name value is persisted as a task parameter until that time):

## TaskFlow (continued 1)

```
@task
def hello_name(name: str):
    print(f'Hello {name}!')

hello_name('Airflow users')

```

If you want to learn more about using TaskFlow, you should consult [the TaskFlow tutorial](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md).

## Context

You can access Airflow [context variables](https://airflow.apache.org/docs/apache-airflow/stable/templates-ref.html#templates-variables) by adding them as keyword arguments as shown in the following example:

```
from airflow.sdk import TaskInstance
from airflow.sdk.types import DagRunProtocol

@task
def print_ti_info(task_instance: TaskInstance, dag_run: DagRunProtocol):
    print(f"Run ID: {task_instance.run_id}")  # Run ID: scheduled__2023-08-09T00:00:00+00:00
    print(f"Task start date: {task_instance.start_date}")  # 2023-08-10 00:00:01+00:00
    print(f"Dag Run logical date: {dag_run.logical_date}")  # 2023-08-09 00:00:00+00:00

```

Alternatively, you may add **kwargs to the signature of your task and all Airflow context variables will be accessible in the kwargs dict:

```
from airflow.sdk import TaskInstance
from airflow.sdk.types import DagRunProtocol

@task
def print_ti_info(**kwargs):
    ti: TaskInstance = kwargs["task_instance"]
    print(f"Run ID: {ti.run_id}")  # Run ID: scheduled__2023-08-09T00:00:00+00:00
    print(f"Task start date: {ti.start_date}")  # 2023-08-10 00:00:01+00:00

    dr: DagRunProtocol = kwargs["dag_run"]
    print(f"Dag Run logical date: {dr.logical_date}")  # 2023-08-09 00:00:00+00:00

```

For a full list of context variables, see [context variables](https://airflow.apache.org/docs/apache-airflow/stable/templates-ref.html#templates-variables).

## Logging

To use logging from your task functions, simply import and use Python’s logging system:

```
logger = logging.getLogger("airflow.task")

```

Every logging line created this way will be recorded in the task log.
