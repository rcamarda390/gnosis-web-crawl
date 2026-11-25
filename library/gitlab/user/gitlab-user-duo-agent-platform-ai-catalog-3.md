---
title: "AI Catalog: Version pinning"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use AI Catalog: Version pinning."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-ai-catalog.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-ai-catalog-2.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-ai-catalog-4.md
---

# AI Catalog

> Source: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI Catalog: Version pinning.

## Version pinning

- Project that manages an agent or flow always on the latest version of that item [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/583024) in GitLab 18.10.

When you turn on an AI Catalog item:

- In a group, GitLab pins the latest version.
- In a project that does not manage that item, GitLab pins the same version as the project's top-level group.

Version pinning means:

- Your project or group uses a fixed version of the item.
- Updates to the agent or flow in the AI Catalog do not affect your configuration.
- You maintain control over when to adopt new versions.

This approach provides stability and predictability for your AI-powered workflows.

When you turn on an AI Catalog item in the project that manages the item, GitLab does not pin a version.
Instead, that project always uses the latest version of the item.

If you turned on an agent or flow in the project that manages it before GitLab 18.10, your configuration remains at the pinned version.

After you update to the latest version for the first time, GitLab automatically uses the latest version from then onwards.

## View the current version

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

To view the current version of an agent or flow:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select either:
   - AI > Agents
   - AI > Flows
1. Select the agent or flow to view its details.

The details page displays:

- The pinned version your project or group is using.
- The version identifier. For example, 1.2.0.
- Details about that specific version's configuration.

## Update to the latest version

Prerequisites:

- You must have the Maintainer or Owner role.

To make your group or project use the latest version of an agent or flow:

1. In the top bar, select Search or go to and find your project or group.
1. In the left sidebar, select either:
   - AI > Agents
   - AI > Flows
1. Select the agent or flow you want to update.
1. Review the latest version carefully. To update, select View latest version > Update to <x.y.z>.

## Maximum number of versions

- [Introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/635191) in GitLab 19.6.

An AI Catalog item can have a maximum of 1,000 versions.
When an item reaches this limit, GitLab displays an error and does not save a new version.
To make more changes, create a new item.

## Configuration size limits

- Separate size limit for flow and external agent YAML [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/247313) in GitLab 19.3.

The configuration of an AI Catalog item cannot exceed a maximum size:

| Item type      | Maximum size | Measured against                             |
|----------------|--------------|----------------------------------------------|
| Custom agent   | 80 KiB       | The stored configuration                     |
| Flow           | 40 KiB       | The YAML configuration you enter             |
| External agent | 40 KiB       | The YAML configuration you enter             |

Flows and external agents have a lower limit. GitLab stores both the YAML you enter and the
structured configuration that GitLab generates from it. Together, these are about twice the size
of the YAML.

If your configuration exceeds the limit, GitLab displays an error and does not save the item.
To resolve the error, reduce the size of your configuration.
