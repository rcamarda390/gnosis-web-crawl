---
title: "Operators: Jinja Templating"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Operators: Jinja Templating."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators-3.md
---

# Operators

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Operators: Jinja Templating.

## Jinja Templating

Airflow leverages the power of [Jinja Templating](http://jinja.pocoo.org/docs/dev/) and this can be a powerful tool to use in combination with [macros](https://airflow.apache.org/docs/apache-airflow/stable/templates-ref.html#templates-ref).

For example, say you want to pass the start of the data interval as an environment variable to a Bash script using the BashOperator:

```
# The start of the data interval as YYYY-MM-DD
date = "{{ ds }}"
t = BashOperator(
    task_id="test_env",
    bash_command="/tmp/test.sh ",
    dag=dag,
    env={"DATA_INTERVAL_START": date},
)

```

Here, {{ ds }} is a templated variable, and because the env parameter of the BashOperator is templated with Jinja, the data interval’s start date will be available as an environment variable named DATA_INTERVAL_START in your Bash script.

You can also pass in a callable instead when Python is more readable than a Jinja template. The callable must accept two named arguments context and jinja_env:

The context parameter is an Airflow’s Context object that provides runtime information for the current task execution. Its contents can be accessed with Python’s standard [dict syntax](https://docs.python.org/3/library/stdtypes.html#mapping-types-dict). It includes all variables available in Jinja templates and is read-only from the perspective of template rendering - while you can access and use its values, modifications won’t affect the task execution environment.

For a complete list of available context variables see [Templates reference](https://airflow.apache.org/docs/apache-airflow/stable/templates-ref.html#templates-variables).

## Jinja Templating (cont. 1)

```
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import jinja2
    from airflow.sdk import Context

def build_complex_command(context: Context, jinja_env: jinja2.Environment) -> str:
    # Access runtime information from the context dictionary
    task_id = context["ti"].task_id
    execution_date = context["ds"]
    with open("file.csv") as f:
        return do_complex_things(f, task_id, execution_date)

t = BashOperator(
    task_id="complex_templated_echo",
    bash_command=build_complex_command,
    dag=dag,
)

```

Since each template field is only rendered once, the callable’s return value will not go through rendering again. Therefore, the callable must manually render any templates. This can be done by calling render_template() on the current task like this:

```
def build_complex_command(context: Context, jinja_env: jinja2.Environment) -> str:
    with open("file.csv") as f:
        data = do_complex_things(f)
    return context["task"].render_template(data, context, jinja_env)

```

You can use templating with every parameter that is marked as “templated” in the documentation. Template substitution occurs just before the pre_execute function of your operator is called.

You can also use templating with nested fields, as long as these nested fields are marked as templated in the structure they belong to: fields registered in template_fields property will be submitted to template substitution, like the path field in the example below:

```
class MyDataReader:
    template_fields: Sequence[str] = ("path",)

    def __init__(self, my_path):
        self.path = my_path

    # [additional code here...]

t = PythonOperator(
    task_id="transform_data",
    python_callable=transform_data,
    op_args=[MyDataReader("/tmp/{{ ds }}/my_file")],
    dag=dag,
)

```

Note

The template_fields property is a class variable and guaranteed to be of a Sequence[str] type (i.e. a list or tuple of strings).
