---
title: "MLflow client compatibility: Supported MLflow client methods and caveats (cont. 2)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use MLflow client compatibility: Supported MLflow client methods and caveats (cont. 2)."
relates_to: ["gitlab-user-project-ml-experiment-tracking-mlflow-client", "gitlab-user-project-ml-experiment-tracking-mlflow-client-4", "gitlab-user-project-ml-experiment-tracking-mlflow-client-6"]
---

# MLflow client compatibility

> Source: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use MLflow client compatibility: Supported MLflow client methods and caveats (cont. 2).

## Supported MLflow client methods and caveats (cont. 2)

| Method                   | Supported       | Version added | Comments                                                                                     |
|--------------------------|-----------------|---------------|----------------------------------------------------------------------------------------------|
| `log_artifacts`          | Yes with caveat | 15.11         | (15.11) `artifact_path` must be empty. Does not support directories.                         |
| `log_batch`              | Yes             | 15.11         |                                                                                              |
| `log_metric`             | Yes             | 15.11         |                                                                                              |
| `log_metrics`            | Yes             | 15.11         |                                                                                              |
| `log_param`              | Yes             | 15.11         |                                                                                              |
| `log_params`             | Yes             | 15.11         |                                                                                              |
| `log_figure`             | Yes             | 15.11         |                                                                                              |
| `log_image`              | Yes             | 15.11         |                                                                                              |
| `log_text`               | Yes with caveat | 15.11         | (15.11) Does not support directories.                                                        |
| `log_dict`               | Yes with caveat | 15.11         | (15.11) Does not support directories.                                                        |

## Supported MLflow client methods and caveats (cont. 3)

| Method                   | Supported       | Version added | Comments                                                                                     |
|--------------------------|-----------------|---------------|----------------------------------------------------------------------------------------------|
| `set_tag`                | Yes             | 15.11         |                                                                                              |
| `set_tags`               | Yes             | 15.11         |                                                                                              |
| `set_terminated`         | Yes             | 15.11         |                                                                                              |
| `end_run`                | Yes             | 15.11         |                                                                                              |
| `update_run`             | Yes             | 15.11         |                                                                                              |
| `log_model`              | Partial         | 15.11         | (15.11) Saves the artifacts, but not the model data. `artifact_path` must be empty.          |
| `load_model`             | Yes             | 17.5          |                                                                                              |
| `download_artifacts`     | Yes             | 17.9          |                                                                                              |
| `list_artifacts`         | Yes             | 17.9          |                                                                                              |

Other MLflowClient methods:
