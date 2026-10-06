---
title: "Best Practices: Airflow Variables (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-10-06
verified_against: "airflow.apache.org stable Needs verification 2026-10-06"
task: "Use Best Practices: Airflow Variables (cont. 1)."
relates_to: ["airflow-apache-airflow-stable-best-practices", "airflow-apache-airflow-stable-best-practices-4", "airflow-apache-airflow-stable-best-practices-6"]
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Best Practices: Airflow Variables (cont. 1).

## Airflow Variables (cont. 1)

```
from airflow.sdk import Variable

foo_var = Variable.get("foo")  # AVOID THAT
bash_use_variable_bad_1 = BashOperator(
    task_id="bash_use_variable_bad_1", bash_command="echo variable foo=${foo_env}", env={"foo_env": foo_var}
)

bash_use_variable_bad_2 = BashOperator(
    task_id="bash_use_variable_bad_2",
    bash_command=f"echo variable foo=${Variable.get('foo')}",  # AVOID THAT
)

bash_use_variable_bad_3 = BashOperator(
    task_id="bash_use_variable_bad_3",
    bash_command="echo variable foo=${foo_env}",
    env={"foo_env": Variable.get("foo")},  # AVOID THAT
)

```

Good example:

```
bash_use_variable_good = BashOperator(
    task_id="bash_use_variable_good",
    bash_command="echo variable foo=${foo_env}",
    env={"foo_env": "{{ var.value.get('foo') }}"},
)

```

```
@task
def my_task():
    var = Variable.get("foo")  # This is ok since my_task is called only during task run, not during Dag scan.
    print(var)

```

For security purpose, you’re recommended to use the [Secrets Backend](security/secrets/secrets-backend/index.html#secrets-backend-configuration) for any variable that contains sensitive data.

## Timetables

Avoid using Airflow Variables/Connections or accessing Airflow database at the top level of your timetable code. Database access should be delayed until the execution time of the Dag. This means that you should not have variables/connections retrieval as argument to your timetable class initialization or have Variable/connection at the top level of your custom timetable module.

Bad example:

```
from airflow.sdk import Variable
from airflow.timetables.interval import CronDataIntervalTimetable

class CustomTimetable(CronDataIntervalTimetable):
    def __init__(self, *args, something=Variable.get("something"), **kwargs):
        self._something = something
        super().__init__(*args, **kwargs)

```

Good example:

```
from airflow.sdk import Variable
from airflow.timetables.interval import CronDataIntervalTimetable

class CustomTimetable(CronDataIntervalTimetable):
    def __init__(self, *args, something="something", **kwargs):
        self._something = Variable.get(something)
        super().__init__(*args, **kwargs)

```

## Triggering Dags after changes

Avoid triggering Dags immediately after changing them or any other accompanying files that you change in the Dag folder.

You should give the system sufficient time to process the changed files. This takes several steps. First the files have to be distributed to scheduler - usually via distributed filesystem or Git-Sync, then scheduler has to parse the Python files and store them in the database. Depending on your configuration, speed of your distributed filesystem, number of files, number of Dags, number of changes in the files, sizes of the files, number of schedulers, speed of CPUS, this can take from seconds to minutes, in extreme cases many minutes. You should wait for your Dag to appear in the UI to be able to trigger it.

In case you see long delays between updating it and the time it is ready to be triggered, you can look at the following configuration parameters and fine tune them according your needs (see details of each parameter by following the links):
- [scheduler_idle_sleep_time](configurations-ref.html#config-scheduler-scheduler-idle-sleep-time)
- [min_file_process_interval](configurations-ref.html#config-dag-processor-min-file-process-interval)
- [refresh_interval](configurations-ref.html#config-dag-processor-refresh-interval)
- [parsing_processes](configurations-ref.html#config-dag-processor-parsing-processes)
- [file_parsing_sort_mode](configurations-ref.html#config-dag-processor-file-parsing-sort-mode)
