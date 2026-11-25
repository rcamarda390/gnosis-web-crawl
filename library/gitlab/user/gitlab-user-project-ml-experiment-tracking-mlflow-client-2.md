---
title: "MLflow client compatibility: Logging parameters and metrics"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use MLflow client compatibility: Logging parameters and metrics."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client.md
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client-3.md
---

# MLflow client compatibility

> Source: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MLflow client compatibility: Logging parameters and metrics.

## Logging parameters and metrics

```python
import mlflow

mlflow.set_experiment(experiment_name="<your_experiment>")

with mlflow.start_run():
    # Parameter keys need to be unique in the scope of the run
    mlflow.log_param(key="param_1", value=1)

    # Metrics can be updated throughout the run
    mlflow.log_metric(key="metrics_1", value=1)
    mlflow.log_metric(key="metrics_1", value=2)
```

## Logging artifacts

```python
import mlflow

mlflow.set_experiment(experiment_name="<your_experiment>")

with mlflow.start_run():
    # Plaintext text files can be logged as artifacts using `log_text`
    mlflow.log_text('Hello, World!', artifact_file='hello.txt')

    mlflow.log_artifact(
        local_path='<local/path/to/file.txt>',
        artifact_path='<optional relative path to log the artifact at>'
    )
```

## Logging models

Models can be logged using one of the supported [MLflow Model flavors](https://mlflow.org/docs/latest/models.html#built-in-model-flavors).
Logging with a model flavor records the metadata, making it easier to manage, load, and deploy models across different tools and environments.

```python
import mlflow
from sklearn.ensemble import RandomForestClassifier

mlflow.set_experiment(experiment_name="<your_experiment>")

with mlflow.start_run():
    # Create and train a simple model
    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(X_train, y_train)

    # Log the model using MLflow sklearn model flavor
    mlflow.sklearn.log_model(model, artifact_path="")
```

## Loading a run

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/509595) in GitLab 17.9.

You can load a run from the GitLab model registry to, for example, make predictions.

```python
import mlflow
import mlflow.pyfunc

run_id = "<your_run_id>"
download_path = "models"  # Local folder to download to

mlflow.pyfunc.load_model(f"runs:/{run_id}/", dst_path=download_path)

sample_input = [[1,0,3,4],[2,0,1,2]]
model.predict(data=sample_input)
```

## Searching experiments, runs, and models

- [Changed](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/268355) to accept order_by as a list in GitLab 19.6.

search_runs and search_experiments send order_by as a list.
GitLab orders by the first entry only and breaks ties on the ID. Later entries are ignored.

```python
runs = mlflow.search_runs(experiment_ids=["<experiment_id>"], order_by=["metrics.accuracy DESC"])
```

Accepted names, each optionally followed by ASC or DESC:

- search_runs: metrics.<name>, created_at or start_time, name or run_name, and id. The attributes. prefix is accepted.
  A metric name can contain dots, like metrics.val.loss.
  Put a metric name that contains spaces in backticks, like metrics.val loss DESC.
- search_experiments and search_registered_models: name, created_at, updated_at or last_updated_timestamp, and id.

For search_runs and search_experiments, an empty entry or a name that is not in this list returns INVALID_PARAMETER_VALUE.

For search_registered_models, the MLflow client sends order_by as query parameters, and GitLab uses only the last entry. Pass one entry. GitLab orders by created_at when the name is not in this list.

## Associating a run to a CI/CD job

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/119454) in GitLab 16.1.
- [Changed](https://gitlab.com/groups/gitlab-org/-/work_items/9423) to beta in GitLab 17.1.

If your training code is being run from a CI/CD job, GitLab can use that information to enhance
run metadata. To associate a run to a CI/CD job:

1. In the [Project CI variables](by-subject/gitlab/ci/gitlab-ci-variables.md), include the following variables:
   - MLFLOW_TRACKING_URI: "<your gitlab endpoint>/api/v4/projects/<your project id>/ml/mlflow"
   - MLFLOW_TRACKING_TOKEN: <your_access_token>

1. In your training code within the run execution context, add the following code snippet:

   ```python
   import os
   import mlflow

   with mlflow.start_run(run_name=f"Run {index}"):
     # Your training code

     # Start of snippet to be included
     if os.getenv('GITLAB_CI'):
       mlflow.set_tag('gitlab.CI_JOB_ID', os.getenv('CI_JOB_ID'))
     # End of snippet to be included
   ```
