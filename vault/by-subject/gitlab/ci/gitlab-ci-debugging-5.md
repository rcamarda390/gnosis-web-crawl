---
title: "Debugging CI/CD pipelines: Error: `Identity verification is required in order to run CI jobs`"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/debugging
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Debugging CI/CD pipelines: Error: `Identity verification is required in order to run CI jobs`."
relates_to: ["gitlab-ci-debugging", "gitlab-ci-debugging-4", "gitlab-ci-debugging-6"]
---

# Debugging CI/CD pipelines

> Source: https://docs.gitlab.com/ci/debugging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Debugging CI/CD pipelines: Error: `Identity verification is required in order to run CI jobs`.

## Error: `Identity verification is required in order to run CI jobs`

{{< details >}}

- Tier: Free
- Offering: GitLab.com

{{< /details >}}

When using GitLab-hosted runners on GitLab.com with a free plan,
if you see an error message that says `Identity verification is required in order to run CI jobs`,
you must complete identity verification.

This requirement helps prevent abuse of free compute resources.
Depending on your risk score, you may need to verify your email, phone number, or add a payment method.
For more information, see [identity verification](../security/identity_verification.md).

To complete validation:

1. In the alert banner, select **Verify my account**.
1. When prompted, follow the identity verification steps.
   You might be required to verify your phone number or add a payment method.
1. Create a new commit or manually trigger a new pipeline.

Alternatively, you can:

- Upgrade to a paid plan.
- Purchase additional compute minutes for your namespace.
- Use project or group runners instead of GitLab-hosted runners.
- Ask your group owner to set up self-managed runners.

## `A CI/CD pipeline must run and be successful before merge` message

This message is shown if the [**Pipelines must succeed**](../user/project/merge_requests/auto_merge.md#require-a-successful-pipeline-for-merge)
setting is enabled in the project and a pipeline has not yet run successfully.
This also applies if the pipeline has not been created yet, or if you are waiting
for an external CI service.

If you don't use pipelines for your project, then you should disable **Pipelines must succeed**
so you can accept merge requests.

## `Checking ability to merge automatically` message

If your merge request is stuck with a `Checking ability to merge automatically`
message that does not disappear after a few minutes, you can try one of these workarounds:

- Refresh the merge request page.
- Close & Re-open the merge request.
- Rebase the merge request with the [`/rebase` quick action](../user/project/quick_actions.md#rebase).
- If you have already confirmed the merge request is ready to be merged, you can merge
  it with the `/merge` quick action.

## `Checking pipeline status` message

This message displays with a spinning status icon ({{< icon name="spinner" >}}) when the merge request
does not yet have a pipeline associated with the latest commit. This might be because:

- GitLab hasn't finished creating the pipeline yet.
- You are using an external CI service and GitLab hasn't heard back from the service yet.
- You are not using CI/CD pipelines in your project.
- You are using CI/CD pipelines in your project, but your configuration prevented a pipeline from running on the source branch for your merge request.
- The latest pipeline was deleted (this is a [known issue](https://gitlab.com/gitlab-org/gitlab/-/issues/214323)).
- The source branch of the merge request is on a private fork.

After the pipeline is created, the message updates with the pipeline status.

In some of these cases, the message might get stuck with the icon spinning endlessly
if the [**Pipelines must succeed**](../user/project/merge_requests/auto_merge.md#require-a-successful-pipeline-for-merge)
setting is enabled. See [issue 334281](https://gitlab.com/gitlab-org/gitlab/-/issues/334281)
for more details.

## `Project <group/project> not found or access denied` message

This message is shown if configuration is added with [`include`](yaml/_index.md#include) and either:

- The configuration refers to a project that can't be found.
- The user that is running the pipeline is unable to access any included projects.

To resolve this, check that:

- The path of the project is in the format `my-group/my-project` and does not include
  any folders in the repository.
- The user running the pipeline is a [member of the projects](../user/project/members/_index.md#add-users-to-a-project)
  that contain the included files. Users must also have the [permission](../user/permissions.md#project-cicd)
  to run CI/CD jobs in the same projects.
