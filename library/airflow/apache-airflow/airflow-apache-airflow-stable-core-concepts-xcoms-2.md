---
title: "XComs: Object Storage XCom Backend"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/xcoms.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use XComs: Object Storage XCom Backend."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-xcoms.md
---

# XComs

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/xcoms.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use XComs: Object Storage XCom Backend.

## Object Storage XCom Backend

The default XCom backend, BaseXCom, stores XComs in the Airflow database, which works well for small values but can cause issues with large values or a high volume of XComs. To overcome this limitation, object storage is recommended for efficiently handling larger data. For a detailed overview, refer to the [documentation](https://airflow.apache.org/docs/apache-airflow-providers-common-io/stable/xcom_backend.html).

## Custom XCom Backends

The XCom system has interchangeable backends, and you can set which backend is being used via the xcom_backend configuration option. A backend is a subclass of BaseXCom.

A backend that keeps values outside the metadata database overrides store_value, which receives an [XComCoordinate](https://airflow.apache.org/docs/task-sdk/stable/api.html#airflow.sdk.bases.xcom.XComCoordinate), stores the value and returns what the XCom row holds, and load_value, which turns that row value back into the value. XComCoordinate.build_path builds a storage location that is unique per task instance, or per write when the writer cannot know the task instance. The key is chosen by the Dag author and can look like a file extension, so pass a suffix that names the stored format if your backend reads the format back from the object name.

Override purge to remove the stored data when the Task SDK deletes an XCom, either through XCom.delete or when a task instance clears its XComs as it starts again. purge is not called when a row is removed through the REST API, the UI or airflow db clean, so those leave the stored data behind.

A backend that only overrides serialize_value and deserialize_value keeps working, but cannot be used with Dags that use task loops: every iteration of a task in a loop is a separate task instance, and only store_value can tell them apart.

## Verifying Custom XCom Backend usage in Containers

Depending on where Airflow is deployed i.e., local, Docker, K8s, etc. it can be useful to be assured that a custom XCom backend is actually being initialized. For example, the complexity of the container environment can make it more difficult to determine if your backend is being loaded correctly during container deployment. Luckily the following guidance can be used to assist you in building confidence in your custom XCom implementation.

If you can exec into a terminal in an Airflow container, you can then print out the actual XCom class that is being used:

```
from airflow.sdk.execution_time.xcom import XCom

print(XCom.__name__)

```
