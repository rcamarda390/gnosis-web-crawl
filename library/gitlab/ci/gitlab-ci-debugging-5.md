---
title: "Debugging CI/CD pipelines: A CI/CD pipeline must run and be successful before merge message"
category: ci
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/ci/debugging
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Debugging CI/CD pipelines: A CI/CD pipeline must run and be successful before merge message."
relates_to:
  - by-subject/gitlab/ci/gitlab-ci-debugging.md
  - by-subject/gitlab/ci/gitlab-ci-debugging-4.md
  - by-subject/gitlab/ci/gitlab-ci-debugging-6.md
---

# Debugging CI/CD pipelines

> Source: https://docs.gitlab.com/ci/debugging · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugging CI/CD pipelines: A CI/CD pipeline must run and be successful before merge message.

## A CI/CD pipeline must run and be successful before merge message

This message is shown if the [](https://docs.gitlab.com/user/project/merge_requests/auto_merge.md#require-a-successful-pipeline-for-merge)
setting is enabled in the project and a pipeline has not yet run successfully.
This also applies if the pipeline has not been created yet, or if you are waiting
for an external CI service.

If you don't use pipelines for your project, then you should disable 
so you can accept merge requests.

## Checking ability to merge automatically message

If your merge request is stuck with a Checking ability to merge automatically
message that does not disappear after a few minutes, you can try one of these workarounds:

- Refresh the merge request page.
- Close & Re-open the merge request.
- Rebase the merge request with the [/rebase quick action](by-subject/gitlab/user/gitlab-user-project-quick-actions.md).
- If you have already confirmed the merge request is ready to be merged, you can merge
  it with the /merge quick action.

## Checking pipeline status message

This message displays with a spinning status icon when the merge request
does not yet have a pipeline associated with the latest commit. This might be because:

- GitLab hasn't finished creating the pipeline yet.
- You are using an external CI service and GitLab hasn't heard back from the service yet.
- You are not using CI/CD pipelines in your project.
- You are using CI/CD pipelines in your project, but your configuration prevented a pipeline from running on the source branch for your merge request.
- The latest pipeline was deleted (this is a [known issue](https://gitlab.com/gitlab-org/gitlab/-/issues/214323)).
- The source branch of the merge request is on a private fork.

After the pipeline is created, the message updates with the pipeline status.

In some of these cases, the message might get stuck with the icon spinning endlessly
if the [](https://docs.gitlab.com/user/project/merge_requests/auto_merge.md#require-a-successful-pipeline-for-merge)
setting is enabled. See [issue 334281](https://gitlab.com/gitlab-org/gitlab/-/issues/334281)
for more details.

## Project <group/project> not found or access denied message

This message is shown if configuration is added with [include](by-subject/gitlab/ci/gitlab-ci-yaml.md) and either:

- The configuration refers to a project that can't be found.
- The user that is running the pipeline is unable to access any included projects.

To resolve this, check that:

- The path of the project is in the format my-group/my-project and does not include
  any folders in the repository.
- The user running the pipeline is a [member of the projects](by-subject/gitlab/user/gitlab-user-project-members.md)
  that contain the included files. Users must also have the [permission](https://docs.gitlab.com/user/permissions.md#project-cicd)
  to run CI/CD jobs in the same projects.

## The parsed YAML is too big message

This message displays when the YAML configuration is too large or nested too deeply.
YAML files with a large number of includes, and thousands of lines overall, are
more likely to hit this memory limit. For example, a YAML file that is 200 kb is
likely to hit the default memory limit.

To reduce the configuration size, you can:

- Check the length of the expanded CI/CD configuration in the pipeline editor's
  [Full configuration](https://docs.gitlab.com/ci/pipeline_editor/_index.md#view-full-configuration) tab. Look for
  duplicated configuration that can be removed or simplified.
- Move long or repeated script sections into standalone scripts in the project.
- Use [parent and child pipelines](https://docs.gitlab.com/ci/pipelines/downstream_pipelines.md#parent-child-pipelines) to move some
  work to jobs in an independent child pipeline.

On GitLab Self-Managed, you can [increase the size limits](https://docs.gitlab.com/administration/cicd/limits.md#maximum-size-and-depth-of-cicd-configuration-yaml-files).

## 500 error when editing the .gitlab-ci.yml file

A loop of included configuration files can cause a 500 error when editing the .gitlab-ci.yml file
with the [web editor](https://docs.gitlab.com/user/project/repository/web_editor.md).

Ensure that included configuration files do not create a loop of references to each other.
