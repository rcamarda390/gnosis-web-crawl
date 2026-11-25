---
title: "FAQ: What does execution_date mean?"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/faq.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use FAQ: What does execution_date mean?."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-6.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-faq-8.md
---

# FAQ

> Source: https://airflow.apache.org/docs/apache-airflow/stable/faq.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use FAQ: What does execution_date mean?.

## What does execution_date mean?

Execution date or execution_date is a historical name for what is called a logical date, and also usually the start of the data interval represented by a Dag run.

Airflow was developed as a solution for ETL needs. In the ETL world, you typically summarize data. So, if you want to summarize data for 2016-02-19, you would do it at 2016-02-20 midnight UTC, which would be right after all data for 2016-02-19 becomes available. This interval between midnights of 2016-02-19 and 2016-02-20 is called the data interval, and since it represents data in the date of 2016-02-19, this date is also called the run’s logical date, or the date that this Dag run is executed for, thus execution date.

For backward compatibility, a datetime value execution_date is still available as [Template variables](https://airflow.apache.org/docs/apache-airflow/stable/templates-ref.html#templates-variables) with various formats in Jinja templated fields, and in Airflow’s Python API. It is also included in the context dictionary given to an Operator’s execute function.

```
class MyOperator(BaseOperator):
    def execute(self, context):
        logging.info(context["execution_date"])

```

However, you should always use data_interval_start or data_interval_end if possible, since those names are semantically more correct and less prone to misunderstandings.

Note that ds (the YYYY-MM-DD form of data_interval_start) refers to date *string*, not date *start* as may be confusing to some.

Tip

For more information on logical date, see [Data Interval](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html#data-interval) and [Running Dags](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-dags.md).

## How to create Dags dynamically?

Airflow looks in your DAGS_FOLDER for modules that contain DAG objects in their global namespace and adds the objects it finds in the DagBag. Knowing this, all we need is a way to dynamically assign variable in the global namespace. This is easily done in python using the globals() function for the standard library, which behaves like a simple dictionary.

```
def create_dag(dag_id):
    """
    A function returning a DAG object.
    """

    return DAG(dag_id)

for i in range(10):
    dag_id = f"foo_{i}"
    globals()[dag_id] = DAG(dag_id)

    # or better, call a function that returns a DAG object!
    other_dag_id = f"bar_{i}"
    globals()[other_dag_id] = create_dag(other_dag_id)

```

Even though Airflow supports multiple Dag definition per python file, dynamically generated or otherwise, it is not recommended as Airflow would like better isolation between Dags from a fault and deployment perspective and multiple Dags in the same file goes against that.

## Are top level Python code allowed?

While it is not recommended to write any code outside of defining Airflow constructs, Airflow does support any arbitrary python code as long as it does not break the Dag file processor or prolong file processing time past the [dagbag_import_timeout](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html#config-core-dagbag-import-timeout) value.

A common example is the violation of the time limit when building a dynamic Dag which usually requires querying data from another service like a database. At the same time, the requested service is being swamped with Dag file processors requests for data to process the file. These unintended interactions may cause the service to deteriorate and eventually cause Dag file processing to fail.

Refer to [Dag writing best practices](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md) for more information.
