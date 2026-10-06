---
title: "AI Catalog: Version pinning"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog
last_reviewed: 2026-10-06
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06"
task: "Use AI Catalog: Version pinning."
relates_to: ["gitlab-user-duo-agent-platform-ai-catalog", "gitlab-user-duo-agent-platform-ai-catalog-2", "gitlab-user-duo-agent-platform-ai-catalog-4"]
---

# AI Catalog

> Source: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AI Catalog: Version pinning.

## Version pinning

{{< history >}}

- Project that manages an agent or flow always on the latest version of that item [introduced](https://gitlab.com/gitlab-org/gitlab/-/issues/583024) in GitLab 18.10.

{{< /history >}}

When you enable an AI Catalog item:

- In a group, GitLab pins the latest version.
- In a project that does not manage that item, GitLab pins the same version as the project's top-level group.

Version pinning means:

- Your project or group uses a fixed version of the item.
- Updates to the agent or flow in the AI Catalog do not affect your configuration.
- You maintain control over when to adopt new versions.

This approach provides stability and predictability for your AI-powered workflows.

When you enable an AI Catalog item in the project that manages the item, GitLab does not pin a version.
Instead, that project always uses the latest version of the item.

If you enabled an agent or flow in the project that manages it before GitLab 18.10, your configuration remains at the pinned version.

After you update to the latest version for the first time, GitLab automatically uses the latest version from then onwards.

## View the current version

Prerequisites:

- You must have the Developer, Maintainer, or Owner role.

To view the current version of an agent or flow:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select either:
   - **AI** > **Agents**
   - **AI** > **Flows**
1. Select the agent or flow to view its details.

The details page displays:

- The pinned version your project or group is using.
- The version identifier. For example, `1.2.0`.
- Details about that specific version's configuration.

## Update to the latest version

Prerequisites:

- You must have the Maintainer or Owner role.

To make your group or project use the latest version of an agent or flow:

1. In the top bar, select **Search or go to** and find your project or group.
1. In the left sidebar, select either:
   - **AI** > **Agents**
   - **AI** > **Flows**
1. Select the agent or flow you want to update.
1. Review the latest version carefully. To update, select **View latest version** > **Update to `<x.y.z>`**.

## Configuration size limits

{{< history >}}

- Separate size limit for flow and external agent YAML [introduced](https://gitlab.com/gitlab-org/gitlab/-/merge_requests/247313) in GitLab 19.3.

{{< /history >}}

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

## Item visibility

{{< history >}}

- Restricted visibility [introduced](https://gitlab.com/gitlab-org/gitlab/-/work_items/603253) in GitLab 19.3 [with a feature flag](../../administration/feature_flags/_index.md) named `ai_catalog_internal_visibility`. Enabled by default.
- Generally available in GitLab 19.4. Feature flag `ai_catalog_internal_visibility` removed.

{{< /history >}}

When you create an agent or flow, you select a project to manage it and choose whether the item is
public, private, or restricted.
Visibility controls who can view, enable, and run the item.
These rules apply to custom agents, external agents, and flows.

## Public items

- Can be viewed by anyone and can be turned on in any project that meets the prerequisites.
