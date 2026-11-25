---
title: "Dags: Dag, Task Group & Task Documentation"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags: Dag, Task Group & Task Documentation."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-9.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-11.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags: Dag, Task Group & Task Documentation.

## Dag, Task Group & Task Documentation

It’s possible to add documentation or notes to your Dags, TaskGroups, and task objects that are visible in the web interface.

There are a set of special task attributes that get rendered as rich content if defined:

|  attribute |   rendered to |
|  doc |   monospace |
|  doc_json |   json |
|  doc_yaml |   yaml |
|  doc_md |   markdown |
|  doc_rst |   reStructuredText |

Please note that for Dags and TaskGroups, doc_md is the only attribute interpreted. It can contain a string or the reference to a markdown file. Markdown files are recognized by str ending in .md. Dag documentation is rendered as Markdown, so fenced code blocks, tables, and other common Markdown constructs are supported. Fenced code blocks whose language is math are rendered with KaTeX, and Mermaid diagrams are rendered from fenced code blocks whose language is mermaid. If a relative path is supplied it will be loaded from the path relative to which the Airflow Scheduler or Dag parser was started. If the markdown file does not exist, the passed filename will be used as text, no exception will be displayed. Note that the markdown file is loaded during Dag parsing, changes to the markdown content take one Dag parsing cycle to have changes be displayed.

This is especially useful if your tasks are built dynamically from configuration files, as it allows you to expose the configuration that led to the related tasks in Airflow:

```
"""
### My great Dag
"""

import pendulum
from airflow.providers.standard.operators.empty import EmptyOperator
from airflow.sdk import DAG, TaskGroup

with DAG(
    "my_dag",
    start_date=pendulum.datetime(2021, 1, 1, tz="UTC"),
    schedule="@daily",
    catchup=False,
) as dag:
    dag.doc_md = __doc__

    t = EmptyOperator(task_id="foo")
    t.doc_md = """\
    # Title
    Here's a [url](www.airbnb.com)
    """

    with TaskGroup("extract", doc_md="### Extract tasks"):
        EmptyOperator(task_id="extract_orders")

```

## Packaging Dags

While simpler Dags are usually only in a single Python file, it is not uncommon that more complex Dags might be spread across multiple files and have dependencies that should be shipped with them (“vendored”).

You can either do this all inside of the Dag bundle, with a standard filesystem layout, or you can package the Dag and all of its Python files up as a single zip file. For instance, you could ship two Dags along with a dependency they need as a zip file with the following contents:

```
my_dag1.py
my_dag2.py
package1/__init__.py
package1/functions.py

```

Note that packaged Dags come with some caveats:
- They cannot be used if you have pickling enabled for serialization
- They cannot contain compiled libraries (e.g. libz.so), only pure Python
- They will be inserted into Python’s sys.path and importable by any other code in the Airflow process, so ensure the package names don’t clash with other packages already installed on your system.

In general, if you have a complex set of compiled dependencies and modules, you are likely better off using the Python virtualenv system and installing the necessary packages on your target systems with pip.
