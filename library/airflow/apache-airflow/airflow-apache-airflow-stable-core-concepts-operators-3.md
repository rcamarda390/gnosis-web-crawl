---
title: "Operators: Jinja Templating (cont. 2)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Operators: Jinja Templating (cont. 2)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators-2.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-operators-4.md
---

# Operators

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/operators.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Operators: Jinja Templating (cont. 2).

## Jinja Templating (cont. 2)

Deep nested fields can also be substituted, as long as all intermediate fields are marked as template fields:

```
class MyDataTransformer:
    template_fields: Sequence[str] = ("reader",)

    def __init__(self, my_reader):
        self.reader = my_reader

    # [additional code here...]

class MyDataReader:
    template_fields: Sequence[str] = ("path",)

    def __init__(self, my_path):
        self.path = my_path

    # [additional code here...]

t = PythonOperator(
    task_id="transform_data",
    python_callable=transform_data,
    op_args=[MyDataTransformer(MyDataReader("/tmp/{{ ds }}/my_file"))],
    dag=dag,
)

```

You can pass custom options to the Jinja Environment when creating your Dag. One common usage is to avoid Jinja from dropping a trailing newline from a template string:

```
my_dag = DAG(
    dag_id="my-dag",
    jinja_environment_kwargs={
        "keep_trailing_newline": True,
        # some other jinja2 Environment options here
    },
)

```

See the [Jinja documentation](https://jinja.palletsprojects.com/en/2.11.x/api/#jinja2.Environment) to find all available options.

Some operators will also consider strings ending in specific suffixes (defined in template_ext) to be references to files when rendering fields. This can be useful for loading scripts or queries directly from files rather than including them into Dag code.

For example, consider a BashOperator which runs a multi-line bash script, this will load the file at script.sh and use its contents as the value for bash_command:

```
run_script = BashOperator(
    task_id="run_script",
    bash_command="script.sh",
)

```

By default, paths provided in this way should be provided relative to the Dag’s folder (as this is the default Jinja template search path), but additional paths can be added by setting the template_searchpath arg on the Dag.

In some cases, you may want to exclude a string from templating and use it directly. Consider the following task:

## Jinja Templating (cont. 3)

```
print_script = BashOperator(
    task_id="print_script",
    bash_command="cat script.sh",
)

```

This will fail with TemplateNotFound: cat script.sh since Airflow would treat the string as a path to a file, not a command. We can prevent Airflow from treating this value as a reference to a file by wrapping it in [literal()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.literal). This approach disables the rendering of both macros and files and can be applied to selected nested fields while retaining the default templating rules for the remainder of the content.

```
from airflow.sdk import literal

fixed_print_script = BashOperator(
    task_id="fixed_print_script",
    bash_command=literal("cat script.sh"),
)

```

Added in version 2.8: [literal()](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.literal) was added.

Alternatively, if you want to prevent Airflow from treating a value as a reference to a file, you can override template_ext:

```
fixed_print_script = BashOperator(
    task_id="fixed_print_script",
    bash_command="cat script.sh",
)
fixed_print_script.template_ext = ()

```
