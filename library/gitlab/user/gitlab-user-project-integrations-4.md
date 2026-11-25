---
title: "Project integrations: External wikis"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Project integrations: External wikis."
relates_to:
  - by-subject/gitlab/user/gitlab-user-project-integrations.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-3.md
  - by-subject/gitlab/user/gitlab-user-project-integrations-5.md
---

# Project integrations

> Source: https://docs.gitlab.com/user/project/integrations · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Project integrations: External wikis.

## External wikis

The following integrations add links to external wikis in the left sidebar in your project.
None of these integrations have integration hooks.

| Integration                                              | Description                                         |
|----------------------------------------------------------|-----------------------------------------------------|
| [Confluence Workspace](by-subject/gitlab/user/gitlab-user-project-integrations-confluence.md)                    | Use Confluence Cloud Workspace as an internal wiki. |
| [External wiki](by-subject/gitlab/user/gitlab-user-project-wiki.md) | Link an external wiki.                              |

## Other

| Integration                                                  | Description                                                                              | Integration hooks |
| ------------------------------------------------------------ | ---------------------------------------------------------------------------------------- | ----------------- |
| [Asana](by-subject/gitlab/user/gitlab-user-project-integrations-asana.md) | Add commit messages as comments to Asana tasks. | No |
| Assembla | Manage projects with Assembla. | No |
| [Beyond Identity](by-subject/gitlab/user/gitlab-user-project-integrations-beyond-identity.md) | Verify that GPG keys are authorized by Beyond Identity Authenticator. | No |
| [Datadog](https://docs.gitlab.com/integration/datadog.md) | Trace your GitLab pipelines with Datadog. | Yes |
| [Diffblue Cover](https://docs.gitlab.com/integration/diffblue_cover.md) | Automatically write comprehensive, human-like Java unit tests. | Yes |
| [Emails on push](by-subject/gitlab/user/gitlab-user-project-integrations-emails-on-push.md) | Send commits and diffs on push by email. | No |
| [GitGuardian](by-subject/gitlab/user/gitlab-user-project-integrations-git-guardian.md) | Reject commits based on GitGuardian policies. | No |
| [GitHub](by-subject/gitlab/user/gitlab-user-project-integrations-github.md) | Receive statuses for commits and pull requests. | No |
| [GitLab for Slack app](by-subject/gitlab/user/gitlab-user-project-integrations-gitlab-slack-application.md) | Use the native Slack app to receive notifications and run commands. | No |
| [Google Artifact Management](https://docs.gitlab.com/user/project/google_artifact_management.md) | Manage your artifacts in Google Artifact Registry. | No |
| [Google Cloud IAM](https://docs.gitlab.com/integration/google_cloud_iam.md) | Manage permissions for Google Cloud resources with Identity and Access Management (IAM). | No |
| [Jira](https://docs.gitlab.com/integration/jira/_index.md) | Use Jira as an issue tracker. | No |
| [Mattermost slash commands](by-subject/gitlab/user/gitlab-user-project-integrations-mattermost-slash-commands.md) | Run slash commands from a Mattermost chat environment. | No |
| [Pipeline status emails](by-subject/gitlab/user/gitlab-user-project-integrations-pipeline-status-emails.md) | Send the pipeline status to a list of recipients by email. | No |
| [Pivotal Tracker](by-subject/gitlab/user/gitlab-user-project-integrations-pivotal-tracker.md) | Add commit messages as comments to Pivotal Tracker stories. | No |

## Other (cont. 1)

| Integration                                                  | Description                                                                              | Integration hooks |
| ------------------------------------------------------------ | ---------------------------------------------------------------------------------------- | ----------------- |
| [Squash TM](by-subject/gitlab/user/gitlab-user-project-integrations-squash-tm.md) | Update Squash TM requirements when GitLab issues are modified. | Yes |

## Project webhooks

Some integrations use [webhooks](by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md) for external applications.

You can configure a project webhook to listen for specific events
like pushes, issues, or merge requests. When the webhook is triggered,
GitLab sends a POST request with data to a specified webhook URL.

For a list of integrations that use webhooks, see Available integrations.

## Push hook limit

If a single push includes changes to more than three branches or tags, integrations
supported by push_hooks and tag_push_hooks events are not executed.

To change the number of supported branches or tags, configure the
[push_event_hooks_limit setting](https://docs.gitlab.com/api/settings.md#available-settings).

## SSL verification

By default, the SSL certificate for outgoing HTTP requests is verified based on
an internal list of certificate authorities. The SSL certificate cannot
be self-signed.

You can disable SSL verification when you configure
[webhooks](by-subject/gitlab/user/gitlab-user-project-integrations-webhooks.md) and some integrations.
