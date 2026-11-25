---
title: "Best Practices: Using DockerOperator or Kubernetes Pod Operator (cont. 1)"
category: apache-airflow
audience: agent
tags: ["airflow"]
source_url: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html
last_reviewed: 2026-11-25
verified_against: "airflow.apache.org stable Needs verification 2026-11-25"
task: "Use Best Practices: Using DockerOperator or Kubernetes Pod Operator (cont. 1)."
relates_to:
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-15.md
  - by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-best-practices-17.md
---

# Best Practices

> Source: https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html · Verified against: airflow.apache.org stable Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Best Practices: Using DockerOperator or Kubernetes Pod Operator (cont. 1).

## Using DockerOperator or Kubernetes Pod Operator (cont. 1)

The benefits of using those operators are:
- You can run tasks with different sets of both Python and system level dependencies, or even tasks written in completely different language or even different processor architecture (x86 vs. arm).
- The environment used to run the tasks enjoys the optimizations and immutability of containers, where a similar set of dependencies can effectively reuse a number of cached layers of the image, so the environment is optimized for the case where you have multiple similar, but different environments.
- The dependencies can be pre-vetted by the admins and your security team, no unexpected, new code will be added dynamically. This is good for both, security and stability.
- Strong process-level isolation between tasks. Tasks run in separate containers/pods and cannot influence one another at the process or filesystem level. They can still interact through standard Airflow mechanisms (XComs, connections, variables) via the Execution API. See [Airflow Security Model](https://airflow.apache.org/docs/apache-airflow/stable/security/security_model.html) for the full isolation model.

## Using DockerOperator or Kubernetes Pod Operator (cont. 2)

The drawbacks:
- There is an overhead to start the tasks. Usually not as big as when creating virtual environments dynamically, but still significant (especially for the KubernetesPodOperator).
- In case of TaskFlow decorators, the whole method to call needs to be serialized and sent over to the Docker Container or Kubernetes Pod, and there are system-level limitations on how big the method can be. Serializing, sending, and finally deserializing the method on remote end also adds an overhead.
- There is a resources overhead coming from multiple processes needed. Running tasks in case of those two operators requires at least two processes - one process (running in Docker Container or Kubernetes Pod) executing the task, and a supervising process in the Airflow worker that submits the job to Docker/Kubernetes and monitors the execution.
- Your environment needs to have the container images ready upfront. This usually means that you cannot change them on the fly. Adding system dependencies, modifying or changing Python requirements requires an image rebuilding and publishing (usually in your private registry). Iteration time when you work on new dependencies are usually longer and require the developer who is iterating to build and use their own images during iterations if they change dependencies. An appropriate deployment pipeline here is essential to be able to reliably maintain your deployment.
- Your python callable has to be serializable if you want to run it via decorators, also in this case all dependencies that are not available in Airflow environment must be locally imported in the callable you use and the top-level Python code of your Dag should not import/use those libraries.
- You need to understand more details about how Docker Containers or Kubernetes work. The abstraction provided by those two are “leaky”, so you need to understand a bit more about resources, networking, containers etc. in order to author a Dag that uses those operators.

## Using DockerOperator or Kubernetes Pod Operator (cont. 3)

You can see detailed examples of using [airflow.providers.docker.operators.docker.DockerOperator](https://airflow.apache.org/docs/apache-airflow-providers-docker/stable/_api/airflow/providers/docker/operators/docker/index.html#airflow.providers.docker.operators.docker.DockerOperator) in [TaskFlow Docker example](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md) and [airflow.providers.cncf.kubernetes.operators.pod.KubernetesPodOperator](https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/_api/airflow/providers/cncf/kubernetes/operators/pod/index.html#airflow.providers.cncf.kubernetes.operators.pod.KubernetesPodOperator) [TaskFlow Kubernetes example](by-subject/airflow/apache-airflow/airflow-apache-airflow-stable-tutorial-taskflow.md)
