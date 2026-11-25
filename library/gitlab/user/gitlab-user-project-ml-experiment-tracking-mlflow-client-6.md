---
title: "MLflow client compatibility: Supported MLflow client methods and caveats (cont. 3)"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use MLflow client compatibility: Supported MLflow client methods and caveats (cont. 3)."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client.md
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client-5.md
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client-7.md
---

# MLflow client compatibility

> Source: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MLflow client compatibility: Supported MLflow client methods and caveats (cont. 3).

## Supported MLflow client methods and caveats (cont. 3)

| Method                   | Supported       | Version added | Comments                                                                                     |
|--------------------------|-----------------|---------------|----------------------------------------------------------------------------------------------|
| set_tag                | Yes             | 15.11         |                                                                                              |
| set_tags               | Yes             | 15.11         |                                                                                              |
| set_terminated         | Yes             | 15.11         |                                                                                              |
| end_run                | Yes             | 15.11         |                                                                                              |
| update_run             | Yes             | 15.11         |                                                                                              |
| log_model              | Partial         | 15.11         | (15.11) Saves the artifacts, but not the model data. artifact_path must be empty.          |
| load_model             | Yes             | 17.5          |                                                                                              |
| download_artifacts     | Yes             | 17.9          |                                                                                              |
| list_artifacts         | Yes             | 17.9          |                                                                                              |

Other MLflowClient methods:

## Supported MLflow client methods and caveats (cont. 4)

| Method                    | Supported        | Version added | Comments                                         |
|---------------------------|------------------|---------------|--------------------------------------------------|
| create_registered_model | Yes with caveats | 16.8          | See notes                   |
| get_registered_model    | Yes              | 16.8          |                                                  |
| delete_registered_model | Yes              | 16.8          |                                                  |
| update_registered_model | Yes              | 16.8          |                                                  |
| create_model_version    | Yes with caveats | 16.8          | See notes           |
| get_model_version       | Yes              | 16.8          |                                                  |
| get_latest_versions     | Yes with caveats | 16.8          | See notes |
| update_model_version    | Yes              | 16.8          |                                                  |
| create_registered_model | Yes              | 16.8          |                                                  |
| create_registered_model | Yes              | 16.8          |                                                  |
