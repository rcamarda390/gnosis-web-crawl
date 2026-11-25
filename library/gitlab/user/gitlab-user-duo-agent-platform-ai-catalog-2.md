---
title: "AI Catalog: Location of item definitions"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use AI Catalog: Location of item definitions."
relates_to:
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-ai-catalog.md
  - by-subject/gitlab/user/gitlab-user-duo-agent-platform-ai-catalog-3.md
---

# AI Catalog

> Source: https://docs.gitlab.com/user/duo_agent_platform/ai_catalog · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI Catalog: Location of item definitions.

## Location of item definitions

Item definitions are stored in the AI Catalog instead of the repository.
Each item you create has a project that manages it,
which you select when you create the item. You cannot change the project after you create the item.

Members of the managing project who have the Maintainer or Owner role can edit the item.
The managing project also determines who can view a private or restricted item.
A single project can manage many items.
Items that GitLab provides, such as foundational agents and GitLab-managed external agents,
have no managing project.

To change an item, edit it in the AI Catalog. You do not need a commit or a merge request.
For more information, see [Edit an agent](https://docs.gitlab.com/user/duo_agent_platform/agents/custom.md#edit-an-agent) or [Edit a flow](https://docs.gitlab.com/user/duo_agent_platform/flows/custom.md#edit-a-flow).

When you save a change to the item's configuration, version pinning determines which projects and groups use the new version:

- Projects that do not pin a version, such as the managing project, use the new version immediately.
- Projects and groups pinned to an earlier version keep that version until you update the pin.

A change to the item's name, description, or visibility applies to the item directly
and does not create a version.
For more information, see Version pinning.

## Use a merge request to update the definition

You can store agent and flow definitions in a repository and review changes to them
in merge requests. The [AI Catalog CI/CD component](https://gitlab.com/explore/catalog/components/ai-catalog)
publishes the definitions in the agents/ and flows/ directories to the AI Catalog.
You can configure both directory names. The component runs in tag pipelines.
To add the component and change the directory names, see [Quick Start](https://gitlab.com/components/ai-catalog#quick-start) and [Input Parameters](https://gitlab.com/components/ai-catalog#input-parameters) in the component README.

To update an item definition, complete the following steps:

1. Open a merge request with your changes to the definition file.
1. After the merge request merges, [create a tag](https://docs.gitlab.com/user/project/repository/tags/_index.md#create-a-tag) from the default branch. The tag pipeline publishes the change to the AI Catalog.

When you create the tag, the component completes the following actions for each item:

1. Hashes the definition file and compares it with the hash in .ai-catalog-mapping.json
   from the last sync.
1. Skips the item if the file has not changed.
1. If the file has changed, overwrites the item's name, description, and visibility in the
   AI Catalog, and adds a new version if the definition differs.

The component compares against the repository file, not the AI Catalog, so it does not
detect edits made in the AI Catalog editor. Those edits stay in place until the repository
file changes. The next publish then overwrites them.

## Agent and flow versions

- [Introduced](https://gitlab.com/groups/gitlab-org/-/epics/20022) in GitLab 18.7.

Each custom agent and flow in the AI Catalog maintains a version history.
When you make changes to an item's configuration, GitLab automatically creates a new version.
Foundational agents and flows do not use versioning.

GitLab uses semantic versioning to indicate the scope of changes.
For example, an agent can have a version number like 1.0.0 or 1.1.0.
GitLab manages semantic versioning automatically. Updates to agents or flows always increment the minor version.

Versioning ensures that your projects and groups continue to use a stable, tested configuration of an agent or flow.
This prevents unexpected changes from affecting your workflows.

## Creating versions

GitLab creates a version when you:

- Update a custom agent's system prompt.
- Modify an external agent or flow's configuration.

To ensure consistent behavior, versions are immutable.
