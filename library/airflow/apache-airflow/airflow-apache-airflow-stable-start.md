---
title: "Quick Start"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/start.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Quick Start."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-start-2.md
---

# Quick Start

> Source: https://airflow.apache.org/docs/apache-airflow/stable/start.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Quick Start.

Install Airflow on your machine and start it with airflow standalone, which runs the scheduler, Dag processor, triggerer and API server together on a SQLite database. Use it to try Airflow and to develop Dags locally, not in production. For other ways to install and run Airflow, see [Installation of Airflow®](https://airflow.apache.org/docs/apache-airflow/stable/installation/index.html).

## Before you start

You need a Python version that this Airflow release supports; see [Prerequisites](https://airflow.apache.org/docs/apache-airflow/stable/installation/prerequisites.html).

On Windows, set up WSL2 first: run wsl --install in PowerShell as administrator and restart, as described in [Install WSL](https://learn.microsoft.com/en-us/windows/wsl/install). Then run every command below in the Ubuntu terminal that WSL2 installs.

## Install Airflow

Create a virtual environment and install Airflow into it with the [constraints file](https://airflow.apache.org/docs/apache-airflow/stable/installation/installing-from-pypi.html#installation-constraints), which pins every dependency to the version this release was tested with. A later release of a dependency then does not change what you install.

   uv

If you do not have uv yet, install it from the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/). Then create the virtual environment and install Airflow:

```
uv venv
source .venv/bin/activate

AIRFLOW_VERSION=3.4.0
PYTHON_VERSION="$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
CONSTRAINT_URL="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"
uv pip install "apache-airflow==${AIRFLOW_VERSION}" --constraint "${CONSTRAINT_URL}"

```

uv venv uses a Python it finds on your machine. To choose a supported version instead, pass it with --python, and uv downloads it if it is missing.    pip

On Debian and Ubuntu, including WSL2, install the venv module first with sudo apt update && sudo apt install python3-venv. Without it, python3 -m venv fails with The virtual environment was not created successfully because ensurepip is not available.

Then create the virtual environment and install Airflow:

```
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip

AIRFLOW_VERSION=3.4.0
PYTHON_VERSION="$(python -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
CONSTRAINT_URL="https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"
pip install "apache-airflow==${AIRFLOW_VERSION}" --constraint "${CONSTRAINT_URL}"

```

## Install Airflow (cont. 1)

If the virtual environment’s Python is a version this release does not support, no constraints file exists for it and the install stops at the constraints URL. pip reports ERROR: 404 Client Error: Not Found for url: and uv reports error: Error while accessing remote requirements file:, each followed by the URL. Recreate the virtual environment with a supported Python.
