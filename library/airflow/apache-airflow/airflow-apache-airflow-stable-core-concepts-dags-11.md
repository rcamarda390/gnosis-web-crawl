---
title: "Dags: .airflowignore"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Dags: .airflowignore."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-10.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags-12.md
---

# Dags

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dags.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dags: .airflowignore.

## .airflowignore

An .airflowignore file specifies the directories or files in the Dag bundle or PLUGINS_FOLDER that Airflow should intentionally ignore. Airflow supports two syntax flavors for patterns in the file, as specified by the DAG_IGNORE_FILE_SYNTAX configuration parameter (added in Airflow 2.3): regexp and glob.

Note

The default DAG_IGNORE_FILE_SYNTAX is glob in Airflow 3 or later (in previous versions it was regexp).

With the glob syntax (the default), the patterns work just like those in a .gitignore file:
- The * character will match any number of characters, except /
- The ? character will match any single character, except /
- The range notation, e.g. [a-zA-Z], can be used to match one of the characters in a range
- A pattern can be negated by prefixing with !. Patterns are evaluated in order so a negation can override a previously defined pattern in the same file or patterns defined in a parent directory.
- A double asterisk () can be used to match across directories. For example, /__pycache__/ will ignore __pycache__ directories in each sub-directory to infinite depth.
- If there is a / at the beginning or middle (or both) of the pattern, then the pattern is relative to the directory level of the particular .airflowignore file itself. Otherwise the pattern may also match at any level below the .airflowignore level.

For the regexp pattern syntax, each line in .airflowignore specifies a regular expression pattern, and directories or files whose names (not Dag id) match any of the patterns would be ignored (under the hood, Pattern.search() is used to match the pattern). Use the # character to indicate a comment; all characters on lines starting with # will be ignored.

The .airflowignore file should be put in your Dag bundle. For example, you can prepare a .airflowignore file with the glob syntax

```
**/*project_a*
tenant_[0-9]*

```

## .airflowignore (cont. 1)

Then files like project_a_dag_1.py, TESTING_project_a.py, tenant_1.py, project_a/dag_1.py, and tenant_1/dag_1.py in your Dag bundle would be ignored (If a directory’s name matches any of the patterns, this directory and all its subfolders would not be scanned by Airflow at all. This improves efficiency of Dag finding).

The scope of a .airflowignore file is the directory it is in plus all its subfolders. You can also prepare .airflowignore file for a subfolder in your Dag bundle and it would only be applicable for that subfolder.

## Dag Dependencies

Added in Airflow 2.1

While dependencies between tasks in a Dag are explicitly defined through upstream and downstream relationships, dependencies between Dags are a bit more complex. In general, there are two ways in which one Dag can depend on another:
- triggering - [TriggerDagRunOperator](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/operators/trigger_dagrun/index.html#airflow.providers.standard.operators.trigger_dagrun.TriggerDagRunOperator)
- waiting - [ExternalTaskSensor](https://airflow.apache.org/docs/apache-airflow-providers-standard/stable/_api/airflow/providers/standard/sensors/external_task/index.html#airflow.providers.standard.sensors.external_task.ExternalTaskSensor)

Additional difficulty is that one Dag could wait for or trigger several runs of the other Dag with different data intervals. These dependencies are calculated by the scheduler during Dag serialization.

The dependency detector is configurable, so you can implement your own logic different than the defaults in DependencyDetector
