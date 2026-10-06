---
title: "Best Practices: Using DockerOperator or Kubernetes Pod Operator (cont. 2)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-10-06
verified_against: "airflow.apache.org stable Needs verification 2026-10-06"
task: "Use Best Practices: Using DockerOperator or Kubernetes Pod Operator (cont. 2)."
relates_to: ["airflow-apache-airflow-stable-best-practices", "airflow-apache-airflow-stable-best-practices-15"]
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Best Practices: Using DockerOperator or Kubernetes Pod Operator (cont. 2).

## Using DockerOperator or Kubernetes Pod Operator (cont. 2)

The drawbacks:
- There is an overhead to start the tasks. Usually not as big as when creating virtual environments dynamically, but still significant (especially for the KubernetesPodOperator).
- In case of TaskFlow decorators, the whole method to call needs to be serialized and sent over to the Docker Container or Kubernetes Pod, and there are system-level limitations on how big the method can be. Serializing, sending, and finally deserializing the method on remote end also adds an overhead.
- There is a resources overhead coming from multiple processes needed. Running tasks in case of those two operators requires at least two processes - one process (running in Docker Container or Kubernetes Pod) executing the task, and a supervising process in the Airflow worker that submits the job to Docker/Kubernetes and monitors the execution.
- Your environment needs to have the container images ready upfront. This usually means that you cannot change them on the fly. Adding system dependencies, modifying or changing Python requirements requires an image rebuilding and publishing (usually in your private registry). Iteration time when you work on new dependencies are usually longer and require the developer who is iterating to build and use their own images during iterations if they change dependencies. An appropriate deployment pipeline here is essential to be able to reliably maintain your deployment.
- Your python callable has to be serializable if you want to run it via decorators, also in this case all dependencies that are not available in Airflow environment must be locally imported in the callable you use and the top-level Python code of your Dag should not import/use those libraries.
- You need to understand more details about how Docker Containers or Kubernetes work. The abstraction provided by those two are “leaky”, so you need to understand a bit more about resources, networking, containers etc. in order to author a Dag that uses those operators.

## Using DockerOperator or Kubernetes Pod Operator (cont. 3)

You can see detailed examples of using airflow.operators.providers.Docker in [TaskFlow Docker example](tutorial/taskflow.html#taskflow-docker-environment) and [airflow.providers.cncf.kubernetes.operators.pod.KubernetesPodOperator](/docs/apache-airflow-providers-cncf-kubernetes/stable/_api/airflow/providers/cncf/kubernetes/operators/pod/index.html#airflow.providers.cncf.kubernetes.operators.pod.KubernetesPodOperator) [TaskFlow Kubernetes example](tutorial/taskflow.html#tasfklow-kpo)

## Using multiple Docker Images and Celery Queues

There is a possibility (though it requires a deep knowledge of Airflow deployment) to run Airflow tasks using multiple, independent Docker images. This can be achieved via allocating different tasks to different Queues and configuring your Celery workers to use different images for different Queues. This, however, (at least currently) requires a lot of manual deployment configuration and intrinsic knowledge of how Airflow, Celery and Kubernetes works. Also it introduces quite some overhead for running the tasks - there are less chances for resource reuse and it’s much more difficult to fine-tune such a deployment for cost of resources without impacting the performance and stability.

One of the possible ways to make it more useful is [AIP-46 Runtime isolation for Airflow tasks and Dag parsing](https://cwiki.apache.org/confluence/display/AIRFLOW/AIP-46+Runtime+isolation+for+airflow+tasks+and+dag+parsing). and completion of [AIP-43 Dag Processor Separation](https://cwiki.apache.org/confluence/display/AIRFLOW/AIP-43+DAG+Processor+separation) Until those are implemented, there are very few benefits of using this approach and it is not recommended.

When those AIPs are implemented, however, this will open up the possibility of a more multi-tenant approach, where multiple teams will be able to have completely isolated sets of dependencies that will be used across the full lifecycle of a Dag - from parsing to execution.
