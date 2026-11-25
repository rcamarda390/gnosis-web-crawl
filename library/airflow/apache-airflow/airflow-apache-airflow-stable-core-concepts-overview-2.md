---
title: "Architecture Overview: Deploying Airflow components"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Architecture Overview: Deploying Airflow components."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-overview.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-core-concepts-overview-3.md
---

# Architecture Overview

> Source: https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/overview.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Architecture Overview: Deploying Airflow components.

## Deploying Airflow components

All the components are Python applications that can be deployed using various deployment mechanisms.

They can have extra installed packages installed in their Python environment. This is useful for example to install custom operators or sensors or extend Airflow functionality with custom plugins.

While Airflow can be run in a single machine and with simple installation where only scheduler, Dag processor and API server are deployed, Airflow is designed to be scalable and secure, and is able to run in a distributed environment - where various components can run on different machines, with different security perimeters and can be scaled by running multiple instances of the components above.

The separation of components also allow for increased security, by isolating the components from each other and by allowing to perform different tasks. For example separating Dag processor from scheduler makes sure that the scheduler does not have access to the Dag bundles and cannot execute code provided by Dag author.

Also while single person can run and manage Airflow installation, Airflow Deployment in more complex setup can involve various roles of users that can interact with different parts of the system, which is an important aspect of secure Airflow deployment. The roles are described in detail in the [Airflow Security Model](https://airflow.apache.org/docs/apache-airflow/stable/security/security_model.html) and generally speaking include:
- Deployment Manager - a person that installs and configures Airflow and manages the deployment
- Dag author - a person that writes Dags and submits them to Airflow
- Operations User - a person that triggers Dags and tasks and monitors their execution

## Architecture Diagrams

The diagrams below show different ways to deploy Airflow - gradually from the simple “one machine” and single person deployment, to a more complex deployment with separate components, separate user roles and finally with more isolated security perimeters.

The meaning of the different connection types in the diagrams below is as follows:
- brown solid lines represent Dag bundles submission and synchronization
- blue solid lines represent deploying and accessing installed packages and plugins
- black dashed lines represent control flow of workers by the scheduler (via executor)
- black solid lines represent accessing the UI to manage execution of the workflows
- red dashed lines represent accessing the metadata database
- green solid lines represent workers communicating with the API server through the Execution API

## Basic Airflow deployment

This is the simplest deployment of Airflow, usually operated and managed on a single machine. Such a deployment usually uses the LocalExecutor, where the scheduler and the workers are in the same Python process. The Dag processor runs on the same machine, reads Dag files from the Dag bundle and serializes them into the metadata database for the scheduler to read. The API server runs on the same machine as the scheduler.

Such an installation typically does not separate user roles - deployment, configuration, operation, authoring and maintenance are all done by the same person and there are no security perimeters between the components.

If you want to run Airflow on a single machine in a simple single-machine setup, you can skip the more complex diagrams below and go straight to the Workloads section.
