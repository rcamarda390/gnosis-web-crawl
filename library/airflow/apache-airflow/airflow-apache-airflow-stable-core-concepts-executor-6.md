---
title: "Executor: Compatibility Attributes (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Executor: Compatibility Attributes (cont. 1)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor-5.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-executor-7.md
---

# Executor

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/index.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Executor: Compatibility Attributes (cont. 1).

## Compatibility Attributes (cont. 1)

UUID-capable executors use get_workload_key(workload) and get_task_key(ti) for executor bookkeeping. These helpers return TaskInstanceUuid for task workloads. TaskInstanceUuid wraps the task instance UUID and is available from airflow.executors.workloads.types. Executor queues and results use this distinct key; the task instance model and workload DTO retain their UUID-valued id fields. ExecuteTask.key retains its coordinate-based value for existing providers. Providers supporting older Airflow releases must guard use of these helpers with AIRFLOW_V_3_4_PLUS or feature detection and retain their paths for older Airflow versions.

The scheduler translates legacy coordinate events using UUIDs captured during submission or adoption; it never resolves them against the current database row. Unknown or ambiguous identities are discarded. Legacy executors cannot distinguish a delayed event from a new attempt that reuses the entire coordinate key, including the try number. Features requiring isolation across such reuse must require supports_task_instance_uuid. Updating dispatch keys alone does not satisfy this capability: remote results and adopted tasks must retain the UUID of the submitted attempt.

## CLI

Important

Starting in Airflow 3.2.0, provider-level CLI commands are available to manage core extensions such as auth managers and executors. Implementing provider-level CLI commands can reduce CLI startup time by avoiding heavy imports when they are not required. See [provider-level CLI](https://airflow.apache.org/docs/apache-airflow-providers/core-extensions/cli-commands.html) for implementation guidance.

Executors may vend CLI commands which will be included in the airflow command line tool by implementing the get_cli_commands method. Executors such as CeleryExecutor and KubernetesExecutor for example, make use of this mechanism. The commands can be used to setup required workers, initialize environment or set other configuration. Commands are only vended for the currently configured executor. A pseudo-code example of implementing CLI command vending from an executor can be seen below:

```
@staticmethod
def get_cli_commands() -> list[GroupCommand]:
    sub_commands = [
        ActionCommand(
            name="command_name",
            help="Description of what this specific command does",
            func=lazy_load_command("path.to.python.function.for.command"),
            args=(),
        ),
    ]

    return [
        GroupCommand(
            name="my_cool_executor",
            help="Description of what this group of commands do",
            subcommands=sub_commands,
        ),
    ]

```

Note

Currently there are no strict rules in place for the Airflow command namespace. It is up to developers to use names for their CLI commands that are sufficiently unique so as to not cause conflicts with other Airflow executors or components.

Note

When creating a new executor, or updating any existing executors, be sure to not import or execute any expensive operations/code at the module level. Executor classes are imported in several places and if they are slow to import this will negatively impact the performance of your Airflow environment, especially for CLI commands.
