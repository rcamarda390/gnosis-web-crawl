---
title: "Quick Start: Start Airflow"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/start.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Quick Start: Start Airflow."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-start.md
---

# Quick Start

> Source: https://airflow.apache.org/docs/apache-airflow/stable/start.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start: Start Airflow.

## Start Airflow

With the virtual environment activated, start every component with one command:

```
airflow standalone

```

On the first run, Airflow creates ~/airflow with its configuration file airflow.cfg and a SQLite database, and generates a password for the admin user. The password appears near the start of the output. Once the API server, scheduler, Dag processor and triggerer are all running, Airflow prints a ready banner. The components’ logs fill the lines in between:

```
standalone | Starting Airflow Standalone
[warning  ] SimpleAuthManager is active but the deployment shape looks like production (non-sqlite backend, non-local API host, or a distributed executor). ...
Simple auth manager | Password for user 'admin': <generated-password>
...
standalone | Airflow is ready
standalone | Airflow Standalone is for development purposes only. Do not use this in production!

```

The SimpleAuthManager is active but the deployment shape looks like production warning is expected for a local standalone run: the API server listens on 0.0.0.0 by default, which the warning treats as a non-local host.

Press Ctrl+C to stop every component.

Airflow keeps its files in ~/airflow unless you set AIRFLOW_HOME. If you set it, export the same value in every terminal before you run airflow: a terminal without it uses ~/airflow, with a separate database and password. To start Airflow again later, open a terminal in the directory where you created the virtual environment, run source .venv/bin/activate, then airflow standalone.

## Log in and run a Dag

Open http://localhost:8080 and log in as admin with the password from the Password for user 'admin' line. Airflow prints that line only on the first run; later runs print a line saying the password was previously generated, with the path of the file that holds it. To read the file:

```
cat "${AIRFLOW_HOME:-$HOME/airflow}/simple_auth_manager_passwords.json.generated"

```

It maps each user to their password:

```
{"admin": "<generated-password>"}

```

Airflow loads a set of example Dags, all paused. Open Dags, find example_bash_operator, and switch on its toggle to unpause it. The scheduler starts a run within a few seconds; click the Dag name to follow its tasks.

## What’s next

- [Tutorials](https://airflow.apache.org/docs/apache-airflow/stable/tutorial/index.html) to write your first Dag
- [Installation from PyPI](https://airflow.apache.org/docs/apache-airflow/stable/installation/installing-from-pypi.html) for extras, providers, and how constraints files work
- [Configuration Reference](https://airflow.apache.org/docs/apache-airflow/stable/configurations-ref.html) for the settings in airflow.cfg
- [Starting components separately](https://airflow.apache.org/docs/apache-airflow/stable/installation/index.html#starting-components-separately) to run the API server, scheduler, Dag processor, and triggerer as separate processes
- [Running Airflow in Docker](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/index.html) or [Helm Chart for Apache Airflow](https://airflow.apache.org/docs/helm-chart/stable/index.html) for container and Kubernetes setups
- [Production Deployment](https://airflow.apache.org/docs/apache-airflow/stable/administration-and-deployment/production-deployment.html) when you move beyond standalone
- [How-to Guides](https://airflow.apache.org/docs/apache-airflow/stable/howto/index.html) for common configuration tasks
