---
title: "Operators: Rendering Fields as Native Python Objects"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Operators: Rendering Fields as Native Python Objects."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators-5.md
---

# Operators

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Operators: Rendering Fields as Native Python Objects.

## Rendering Fields as Native Python Objects

By default, all Jinja templates in template_fields are rendered as strings. This however is not always desired. For example, let’s say an extract task pushes a dictionary {"1001": 301.27, "1002": 433.21, "1003": 502.22} to [XCom](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-xcoms.md):

```
@task(task_id="extract")
def extract():
    data_string = '{"1001": 301.27, "1002": 433.21, "1003": 502.22}'
    return json.loads(data_string)

```

If a task depends on extract, order_data argument is passed a string "{'1001': 301.27, '1002': 433.21, '1003': 502.22}":

```
def transform(order_data):
    total_order_value = sum(order_data.values())  # Fails because order_data is a str :(
    return {"total_order_value": total_order_value}

transform = PythonOperator(
    task_id="transform",
    op_kwargs={"order_data": "{{ ti.xcom_pull('extract') }}"},
    python_callable=transform,
)

extract() >> transform

```

There are two solutions if we want to get the actual dict instead. The first is to use a callable:

```
def render_transform_op_kwargs(context, jinja_env):
    order_data = context["ti"].xcom_pull("extract")
    return {"order_data": order_data}

transform = PythonOperator(
    task_id="transform",
    op_kwargs=render_transform_op_kwargs,
    python_callable=transform,
)

```

Alternatively, Jinja can also be instructed to render a native Python object. This is done by passing render_template_as_native_obj=True to the Dag. This makes Airflow use [NativeEnvironment](https://jinja.palletsprojects.com/en/2.11.x/nativetypes/) instead of the default SandboxedEnvironment:

```
with DAG(
    dag_id="example_template_as_python_object",
    schedule=None,
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    catchup=False,
    render_template_as_native_obj=True,
):
    transform = PythonOperator(
        task_id="transform",
        op_kwargs={"order_data": "{{ ti.xcom_pull('extract') }}"},
        python_callable=transform,
    )

```

Note

## Rendering Fields as Native Python Objects (cont. 1)

NativeEnvironment renders values according to Python literal rules. This is useful when a template should produce a list, dict, number, or boolean, but it also means a string that looks like a number, such as "42", can be rendered as the integer 42. Keep the default string rendering, use a callable template field, or add explicit quoting if the task needs the value to stay a string.

## Reserved params keyword

In Apache Airflow 2.2.0 params variable is used during Dag serialization. Please do not use that name in third party operators. If you upgrade your environment and get the following error:

```
AttributeError: 'str' object has no attribute '__module__'

```

change name from params in your operators.

### Templating Conflicts with f-strings

When constructing strings for templated fields (like bash_command in BashOperator) using Python f-strings, be mindful of the interaction between f-string interpolation and Jinja templating syntax. Both use curly braces ({}).

Python f-strings interpret double curly braces ({{ and }}) as escape sequences for literal single braces ({ and }). However, Jinja uses double curly braces ({{ variable }}) to denote variables for templating.

If you need to include a Jinja template expression (e.g., {{ ds }}) literally within a string defined using an f-string, so that Airflow’s Jinja engine can process it later, you must escape the braces for the f-string by doubling them again. This means using four curly braces:

```
t1 = BashOperator(
    task_id="fstring_templating_correct",
    bash_command=f"echo Data interval start: {{{{ ds }}}}",
    dag=dag,
)

python_var = "echo Data interval start:"

t2 = BashOperator(
    task_id="fstring_templating_simple",
    bash_command=f"{python_var} {{{{ ds }}}}",
    dag=dag,
)

```

This ensures the f-string processing results in a string containing the literal double braces required by Jinja, which Airflow can then template correctly before execution. Failure to do this is a common issue for beginners and can lead to errors during DAG parsing or unexpected behavior at runtime when the templating does not occur as expected.
