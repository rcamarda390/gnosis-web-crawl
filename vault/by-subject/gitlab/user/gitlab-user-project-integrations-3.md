---
title: "Project integrations: Stores"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/project/integrations
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use Project integrations: Stores."
relates_to: ["gitlab-user-project-integrations", "gitlab-user-project-integrations-2", "gitlab-user-project-integrations-4"]
---

# Project integrations

> Source: https://docs.gitlab.com/user/project/integrations · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Project integrations: Stores.

## Stores

| Integration                                   | Description                                                    | Integration hooks |
|-----------------------------------------------|----------------------------------------------------------------|-------------------|
| [Apple App Store Connect](apple_app_store.md) | Use GitLab to build and release an app in the Apple App Store. | {{< no >}}        |
| [Google Play](google_play.md)                 | Use GitLab to build and release an app in Google Play.         | {{< no >}}        |
| [Harbor](harbor.md)                           | Use Harbor as the container registry for GitLab.               | {{< no >}}        |
| Packagist                                     | Update your PHP dependencies in Packagist.                     | {{< yes >}}       |

## External issue trackers

The following integrations add links to [external issue trackers](../../../integration/external-issue-tracker.md) in the left sidebar in your project.
None of these integrations have integration hooks.

| Integration                                     | Description                                             | Issue sync  | Can create new issues |
|-------------------------------------------------|---------------------------------------------------------|-------------|-----------------------|
| [Bugzilla](bugzilla.md)                         | Use Bugzilla as an issue tracker.                       | {{< no >}}  | {{< yes >}}           |
| [ClickUp](clickup.md)                           | Use ClickUp as an issue tracker.                        | {{< no >}}  | {{< no >}}            |
| [Custom issue tracker](custom_issue_tracker.md) | Use a custom issue tracker.                             | {{< no >}}  | {{< no >}}            |
| [Engineering Workflow Management (EWM)](ewm.md) | Use EWM as an issue tracker.                            | {{< no >}}  | {{< yes >}}           |
| [Linear](linear.md)                             | Use Linear as an issue tracker.                         | {{< no >}}  | {{< no >}}            |
| [Phorge](phorge.md)                             | Use Phorge as an issue tracker.                         | {{< no >}}  | {{< yes >}}           |
| [Redmine](redmine.md)                           | Use Redmine as an issue tracker.                        | {{< no >}}  | {{< yes >}}           |
| [YouTrack](youtrack.md)                         | Use JetBrains YouTrack as your project's issue tracker. | {{< yes >}} | {{< no >}}            |

## External wikis

The following integrations add links to external wikis in the left sidebar in your project.
None of these integrations have integration hooks.

| Integration                                              | Description                                         |
|----------------------------------------------------------|-----------------------------------------------------|
| [Confluence Workspace](confluence.md)                    | Use Confluence Cloud Workspace as an internal wiki. |
| [External wiki](../wiki/_index.md#link-an-external-wiki) | Link an external wiki.                              |
