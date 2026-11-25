---
title: "Airflow 101: Building Your First Workflow: Understanding Operators"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Airflow 101: Building Your First Workflow: Understanding Operators."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals-4.md
---

# Airflow 101: Building Your First Workflow

> Source: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Airflow 101: Building Your First Workflow: Understanding Operators.

## Understanding Operators

An operator represents a unit of work in Airflow. They are the building blocks of your workflows, allowing you to define what tasks will be executed. While we can use operators for many tasks, Airflow also offers the [TaskFlow API](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md) for a more Pythonic way to define workflows, which we’ll touch on later.

All operators derive from the BaseOperator, which includes the essential arguments needed to run tasks in Airflow. Some popular operators include the PythonOperator, BashOperator, and KubernetesPodOperator. In this tutorial, we’ll focus on the BashOperator to execute some simple bash commands.

## Defining Tasks

To use an operator, you must instantiate it as a task. Tasks dictate how the operator will perform its work within the Dag’s context. In the example below, we instantiate the BashOperator twice to run two different bash scripts. The task_id serves as a unique identifier for each task.

airflow/example_dags/tutorial.py

```
t1 = BashOperator(
    task_id="print_date",
    bash_command="date",
)

t2 = BashOperator(
    task_id="sleep",
    depends_on_past=False,
    bash_command="sleep 5",
    retries=3,
)

```

Notice how we mix operator-specific arguments (like bash_command) with common arguments (like retries) inherited from BaseOperator. This approach simplifies our code. In the second task, we even override the retries parameter to set it to 3.

The precedence for task arguments is as follows:
1. Explicitly passed arguments
1. Values from the default_args dictionary
1. The operator’s default values, if available

Note

Remember, every task must include or inherit the arguments task_id and owner. Otherwise, Airflow will raise an error. Fortunately, a fresh Airflow installation defaults the owner to airflow, so you mainly need to ensure task_id is set.

## Using Jinja for Templating

Airflow harnesses the power of [Jinja Templating](https://jinja.palletsprojects.com/en/2.11.x/), giving you access to built-in parameters and macros to enhance your workflows. This section will introduce you to the basics of templating in Airflow, focusing on the commonly used template variable: {{ ds }}, which represents today’s date stamp.

airflow/example_dags/tutorial.py

```
templated_command = textwrap.dedent(
    """
{% for i in range(5) %}
    echo "{{ ds }}"
    echo "{{ macros.ds_add(ds, 7)}}"
{% endfor %}
"""
)

t3 = BashOperator(
    task_id="templated",
    depends_on_past=False,
    bash_command=templated_command,
)

```

You’ll notice that the templated_command includes logic in {% %} blocks and references parameters like {{ ds }}. You can also pass files to the bash_command, such as bash_command='templated_command.sh', allowing for better organization of your code. You can even define user_defined_macros and user_defined_filters to create your own variables and filters for use in templates. For more on custom filters, refer to the [Jinja Documentation](https://jinja.palletsprojects.com/en/latest/api/#custom-filters).

For more information on the variables and macros that can be referenced in templates, please read through the [Templates reference](https://airflow.apache.org/docs/apache-airflow/stable/templates-ref.html#templates-ref).
