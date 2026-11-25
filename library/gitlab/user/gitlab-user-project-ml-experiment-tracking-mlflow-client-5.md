---
title: "MLflow client compatibility: Supported MLflow client methods and caveats (cont. 1)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use MLflow client compatibility: Supported MLflow client methods and caveats (cont. 1)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client.md
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client-4.md
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client-6.md
---

# MLflow client compatibility

> Source: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MLflow client compatibility: Supported MLflow client methods and caveats (cont. 1).

## Supported MLflow client methods and caveats (cont. 1)

| Method                   | Supported       | Version added | Comments                                                                                     |
|--------------------------|-----------------|---------------|----------------------------------------------------------------------------------------------|
| create_experiment      | Yes             | 15.11         |                                                                                              |
| get_experiment         | Yes             | 15.11         |                                                                                              |
| get_experiment_by_name | Yes             | 15.11         |                                                                                              |
| delete_experiment      | Yes             | 17.5          |                                                                                              |
| set_experiment         | Yes             | 15.11         |                                                                                              |
| get_run                | Yes             | 15.11         |                                                                                              |
| delete_run             | Yes             | 17.5          |                                                                                              |
| start_run              | Yes             | 15.11         | (16.3) If a name is not provided, the run receives a random nickname.                        |
| search_runs            | Yes             | 15.11         | (16.4) experiment_ids supports only a single experiment ID with order by column or metric. |
| log_artifact           | Yes with caveat | 15.11         | (15.11) artifact_path must be empty. Does not support directories.                         |

## Supported MLflow client methods and caveats (cont. 2)

| Method                   | Supported       | Version added | Comments                                                                                     |
|--------------------------|-----------------|---------------|----------------------------------------------------------------------------------------------|
| log_artifacts          | Yes with caveat | 15.11         | (15.11) artifact_path must be empty. Does not support directories.                         |
| log_batch              | Yes             | 15.11         |                                                                                              |
| log_metric             | Yes             | 15.11         |                                                                                              |
| log_metrics            | Yes             | 15.11         |                                                                                              |
| log_param              | Yes             | 15.11         |                                                                                              |
| log_params             | Yes             | 15.11         |                                                                                              |
| log_figure             | Yes             | 15.11         |                                                                                              |
| log_image              | Yes             | 15.11         |                                                                                              |
| log_text               | Yes with caveat | 15.11         | (15.11) Does not support directories.                                                        |
| log_dict               | Yes with caveat | 15.11         | (15.11) Does not support directories.                                                        |
