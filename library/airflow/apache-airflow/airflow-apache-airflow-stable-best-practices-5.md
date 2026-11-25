---
title: "Best Practices: Airflow Variables (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Airflow Variables (cont. 1)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-4.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-6.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Airflow Variables (cont. 1).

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

For security purpose, you’re recommended to use the [Secrets Backend](https://airflow.apache.org/docs/apache-airflow/stable/security/secrets/secrets-backend/index.html#secrets-backend-configuration) for any variable that contains sensitive data.

## Timetables

Avoid using Airflow Variables/Connections or accessing Airflow database anywhere in your timetable code: at the top level of the module, in __init__, and in scheduling methods such as next_dagrun_info. The Dag processor and the scheduler rebuild your timetable from the serialized Dag by calling deserialize, which calls __init__ again, so this code runs every time they load the Dag, not only when the Dag file is parsed. Each load queries the Variable again, and if the lookup fails, for example because the Variable does not exist, the timetable cannot be loaded.

Instead, pass configuration as plain arguments to your timetable and store them with serialize and deserialize, as described in [Customizing Dag Scheduling with Timetables](https://airflow.apache.org/docs/apache-airflow/stable/howto/timetable.html). If the value comes from a Variable, read it in the Dag file and pass it in: it is then serialized with the timetable and refreshed whenever the Dag file is parsed, and the scheduler never looks it up. Reading Variables in the Dag file has its own cost, see Airflow Variables.

Bad example:

```
from airflow.sdk import Variable
from airflow.timetables.interval import CronDataIntervalTimetable

class CustomTimetable(CronDataIntervalTimetable):
    def __init__(self, *args, something=Variable.get("something"), **kwargs):
        self._something = something
        super().__init__(*args, **kwargs)

```

Also a bad example, because __init__ runs again when the scheduler deserializes the timetable:

```
from airflow.sdk import Variable
from airflow.timetables.interval import CronDataIntervalTimetable

class CustomTimetable(CronDataIntervalTimetable):
    def __init__(self, *args, something="something", **kwargs):
        self._something = Variable.get(something)
        super().__init__(*args, **kwargs)

```

Good example:

## Timetables (cont. 1)

```
from typing import Any

from airflow.timetables.interval import CronDataIntervalTimetable

class CustomTimetable(CronDataIntervalTimetable):
    def __init__(self, *args, something="something", **kwargs):
        self._something = something
        super().__init__(*args, **kwargs)

    def serialize(self) -> dict[str, Any]:
        return {**super().serialize(), "something": self._something}

    @classmethod
    def deserialize(cls, data: dict[str, Any]) -> "CustomTimetable":
        timetable = super().deserialize(data)
        timetable._something = data["something"]
        return timetable

```

and in the Dag file:

```
from airflow.sdk import DAG, Variable

with DAG(
    dag_id="my_dag",
    schedule=CustomTimetable("0 0 * * *", timezone="UTC", something=Variable.get("something")),
):
    ...

```
