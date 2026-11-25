---
title: "MLflow client compatibility"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use MLflow client compatibility."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client-2.md
---

# MLflow client compatibility

> Source: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MLflow client compatibility.

- Tier: Free, Premium, Ultimate
- Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/8560) in GitLab 15.11.
- [Generally available](https://gitlab.com/groups/gitlab-org/-/work_items/9341) in GitLab 17.8.

[MLflow](https://mlflow.org/) is a popular open source tool for Machine Learning experiment tracking.
GitLab [Model experiment tracking](by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client.md) and GitLab
[Model registry](https://docs.gitlab.com/user/project/ml/model_registry/_index.md) are compatible with the MLflow client. The setup requires minimal changes to existing code.

## Enable MLflow client integration

Prerequisites:

- A GitLab-compatible Python client:
  - Recommended: The [GitLab MLOps Python client](https://gitlab.com/gitlab-org/modelops/mlops/gitlab-mlops).
  - Another option is the MLflow client version. The MLflow client is [compatible with GitLab](https://gitlab.com/gitlab-org/modelops/mlops/mlflow-compatibility-qa).
- A [personal](https://docs.gitlab.com/user/profile/personal_access_tokens.md), [project](https://docs.gitlab.com/user/project/settings/project_access_tokens.md), or [group](https://docs.gitlab.com/user/group/settings/group_access_tokens.md) access token with the Developer, Maintainer, or Owner role and the api scope.
- The project ID. To find the project ID:
  1. In the top bar, select Search or go to and find your project.
  1. Select Settings > General.

To use MLflow client compatibility from a local environment:

1. Set the tracking URI and token environment variables on the host that runs the code.
   This can be your local environment, CI pipeline, or remote host. For example:

   ```shell
   export MLFLOW_TRACKING_URI="<your gitlab endpoint>/api/v4/projects/<your project id>/ml/mlflow"
   export MLFLOW_TRACKING_TOKEN="<your_access_token>"
   ```

1. If the training code contains the call to mlflow.set_tracking_uri(), remove it.

In the model registry, you can copy the tracking URI from the overflow menu in the upper right
by selecting the vertical ellipsis .

## Model experiments

When you run the training code, you can use the MLflow client to create experiments,
runs, models, and model versions. You can also use it to log parameters, metrics, metadata, and artifacts to GitLab.

After experiments are logged, they are listed under /<your project>/-/ml/experiments.

Runs are registered and can be explored by selecting an experiment, model, or model version.

## Creating an experiment

```python
import mlflow

# Create a new experiment
experiment_id = mlflow.create_experiment(name="<your_experiment>")

# Setting the active experiment also creates a new experiment if it doesn't exist.
mlflow.set_experiment(experiment_name="<your_experiment>")
```

## Listing experiments

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/263896) to return experiments in pages from the experiments/list endpoint in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named mlflow_bounded_list_responses. Disabled by default.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

MLflow 1.x clients list experiments with list_experiments, which calls the experiments/list endpoint.
MLflow 2.0 removed list_experiments.

When the mlflow_bounded_list_responses feature flag is enabled, experiments/list returns at most
1,000 experiments and a next_page_token:

- mlflow.list_experiments() requests every page.
- MlflowClient().list_experiments() returns one page. To get the next page, pass the returned token as page_token.
- If you call the endpoint directly, pass next_page_token as the page_token parameter.

## Creating a run

```python
import mlflow

# Creating a run requires an experiment ID or an active experiment
mlflow.set_experiment(experiment_name="<your_experiment>")

# Runs can be created with or without a context manager
with mlflow.start_run() as run:
    print(run.info.run_id)
    # Your training code

with mlflow.start_run():
    # Your training code
```
