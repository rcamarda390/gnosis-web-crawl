---
title: "MLflow client compatibility: Request limits"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use MLflow client compatibility: Request limits."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client.md
  - by-subject/gitlab/user/gitlab-user-project-ml-experiment-tracking-mlflow-client-6.md
---

# MLflow client compatibility

> Source: https://docs.gitlab.com/user/project/ml/experiment_tracking/mlflow_client · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MLflow client compatibility: Request limits.

## Request limits

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/263921) in GitLab 19.6 [with a feature flag](https://docs.gitlab.com/administration/feature_flags/_index.md) named mlflow_enforce_request_limits. Disabled by default.
- Enabled on GitLab.com in GitLab 19.6.

> [!flag]
> The availability of this feature is controlled by a feature flag.
> For more information, see the history.

GitLab limits the number of items in some MLflow requests.
When a request has more items than a limit, GitLab rejects the full request.
The response is 400 Bad Request with the INVALID_PARAMETER_VALUE error code.
Endpoint paths are relative to <MLFLOW_TRACKING_URI>/api/2.0/mlflow/.

| Endpoint                   | Client method             | Limit                                                              |
|----------------------------|---------------------------|--------------------------------------------------------------------|
| runs/log-batch           | log_batch               | 1,000 metrics, 100 parameters, 100 tags, and 1,000 items in total. |
| runs/create              | create_run, start_run | 1,000 tags.                                                        |
| experiments/create       | create_experiment       | 1,000 tags.                                                        |
| registered-models/create | create_registered_model | 100 tags.                                                          |
| model-versions/create    | create_model_version    | 100 tags.                                                          |

The runs/log-batch limits are the same as the limits of the MLflow tracking server.
The MLflow Python client splits log_batch, log_metrics, log_params, and set_tags calls
into requests that stay in these limits, so you do not have to split them.
Only direct calls to the REST API can go over the runs/log-batch limits.

## Request limits (cont. 1)

MLflow does not limit the tags in create requests, so the create limits apply only to GitLab.
You can add tags to a registered model or a model version only when you create it,
so each one has at most 100 tags.
To add more tags to a run or an experiment later, use set_tag, log_batch, or set_experiment_tag.

## Known issues

- MLflow client methods not listed in supported methods might still work but have not been tested.
- During creation of experiments and runs, ExperimentTags are stored, even though they are not displayed.
