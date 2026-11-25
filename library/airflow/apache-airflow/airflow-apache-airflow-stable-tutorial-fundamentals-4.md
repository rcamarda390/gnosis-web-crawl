---
title: "Airflow 101: Building Your First Workflow: Adding Dag and Tasks documentation"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Airflow 101: Building Your First Workflow: Adding Dag and Tasks documentation."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals-3.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-fundamentals-5.md
---

# Airflow 101: Building Your First Workflow

> Source: https://airflow.apache.org/docs/apache-airflow/stable/tutorial/fundamentals.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Airflow 101: Building Your First Workflow: Adding Dag and Tasks documentation.

## Adding Dag and Tasks documentation

You can add documentation to your Dag or individual tasks. Dag documentation is rendered as Markdown in the UI. Task documentation can be in plain text, markdown, reStructuredText, JSON, or YAML. When you use doc_md for task documentation, Airflow renders common Markdown features such as inline code, fenced code blocks, fenced code blocks in math that render with KaTeX, and Mermaid diagrams in mermaid fences.

In the tutorial Dag, the print_date task uses doc_md to explain the bash command it runs, describe the downstream sleep and templated tasks, and show the Markdown features available in the Task Instance Details page. It’s a good practice to keep this documentation close to the task it describes.

airflow/example_dags/tutorial.py

````
t1.doc_md = textwrap.dedent(
    """\
#### Print the current date

This task runs `date` by using the `bash_command` argument on `BashOperator`.
In the Task Instance Details page, Airflow renders this documentation from
the task's `doc_md` field. After this task succeeds, Airflow can run both
downstream tasks: `sleep` and `templated`.

```bash
date
```

Math fences are rendered with KaTeX. This tutorial starts one task and then
branches into two downstream tasks:

```math
1\\ \\text{upstream task} + 2\\ \\text{downstream tasks} = 3\\ \\text{tasks}
```

The same dependency is shown as a Mermaid diagram:

```mermaid
graph LR
    print_date[print_date] --> sleep[sleep]
    print_date --> templated[templated]
```
"""
)

dag.doc_md = __doc__  # providing that you have a docstring at the beginning of the Dag; OR
dag.doc_md = """
This is a documentation placed anywhere
"""  # otherwise, type it like this

````

## Setting up Dependencies

In Airflow, tasks can depend on one another. For instance, if you have tasks t1, t2, and t3, you can define their dependencies in several ways:

```
t1.set_downstream(t2)

# This means that t2 will depend on t1
# running successfully to run.
# It is equivalent to:
t2.set_upstream(t1)

# The bit shift operator can also be
# used to chain operations:
t1 >> t2

# And the upstream dependency with the
# bit shift operator:
t2 << t1

# Chaining multiple dependencies becomes
# concise with the bit shift operator:
t1 >> t2 >> t3

# A list of tasks can also be set as
# dependencies. These operations
# all have the same effect:
t1.set_downstream([t2, t3])
t1 >> [t2, t3]
[t2, t3] << t1

```

Be mindful that Airflow will raise errors if it detects cycles in your Dag or if a dependency is referenced multiple times.

## Working with Time Zones

Creating a time zone aware Dag is straightforward. Just ensure you use time zone aware dates with [pendulum](https://github.com/python-pendulum/pendulum). Avoid using the standard library [timezone](by-subject/python/3/python-3-library-datetime.md) as it has known limitations.

## Recap

Congratulations! By now, you should have a basic understanding of how to create a Dag, define tasks and their dependencies, and use templating in Airflow. Your code should resemble the following:

airflow/example_dags/tutorial.py
