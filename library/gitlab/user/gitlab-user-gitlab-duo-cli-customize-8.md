---
title: "Customize the GitLab Duo CLI: Create a plugin"
category: user
audience: agent
tags: ["gitlab"]
source_url: https://docs.gitlab.com/user/gitlab_duo_cli/customize
last_reviewed: 2026-11-25
verified_against: "docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25"
task: "Use Customize the GitLab Duo CLI: Create a plugin."
relates_to:
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize.md
  - by-subject/gitlab/user/gitlab-user-gitlab-duo-cli-customize-7.md
---

# Customize the GitLab Duo CLI

> Source: https://docs.gitlab.com/user/gitlab_duo_cli/customize · Verified against: docs.gitlab.com latest (NOT pinned to 18.11.11-ee) 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize the GitLab Duo CLI: Create a plugin.

## Create a plugin

A plugin is a directory that contains an optional plugin.json manifest and the extensions the
plugin bundles: skills, custom slash commands, and MCP servers.

The plugin.json manifest supports the following fields:

| Field             | Required | Description                                              |
|--------------------|----------|--------------------------------------------------------------|
| name             | Yes      | The plugin's name.                                            |
| version          | No       | The plugin's version.                                         |
| description      | No       | A short description of the plugin.                            |
| defaultEnabled   | No       | Whether the plugin is enabled by default when installed.      |

For example:

```json
{
  "name": "my-plugin",
  "version": "1.0.0",
  "description": "A short description of the plugin.",
  "defaultEnabled": true
}
```

For compatibility with existing community plugins, the GitLab Duo CLI also reads the manifest from
.claude-plugin/plugin.json.

To bundle extensions with your plugin:

## Create a plugin (cont. 1)

- Skills: Add a SKILL.md file to a skills/<skill-name>/ directory in the plugin. For the
  SKILL.md file format, see [create skills](https://docs.gitlab.com/user/duo_agent_platform/customize/agent_skills.md#create-skills).
- Custom slash commands: Add a Markdown file to a commands/ directory in the plugin. The filename
  is the command name, and the file format is the same as a
  custom slash command.
- MCP servers:
  - Recommended: Add an mcp.json file to the root of the plugin, in the format defined by the
    [Agent Plugins specification](https://agent-plugins.org/specification#72-mcp-servers). Use the
    ${PLUGIN_ROOT} variable to reference files inside the plugin, and the ${PLUGIN_DATA}
    variable for a persistent, writable directory that survives plugin updates.
  - For compatibility with existing community plugins, you can instead add a .mcp.json file, in
    the same format as the
    [MCP configuration format](https://docs.gitlab.com/user/gitlab_duo/model_context_protocol/mcp_clients.md#configuration-format).
    Use the ${DUO_PLUGIN_ROOT} variable to reference files inside the plugin.

  If a plugin has both mcp.json and .mcp.json, the GitLab Duo CLI uses only mcp.json.

For example, a marketplace repository with one plugin that bundles a skill, a custom slash command,
and an MCP server:

```plaintext
my-marketplace/
├── marketplace.json
└── plugins/
    └── my-plugin/
        ├── plugin.json
        ├── mcp.json
        ├── commands/
        │   └── my-command.md
        └── skills/
            └── my-skill/
                └── SKILL.md
```

The GitLab Duo CLI determines a plugin's version from, in order of precedence:

1. The version field in the plugin's plugin.json.
1. The version field on the plugin's entry in the marketplace marketplace.json.

If neither field is set, the plugin's version is unknown.

## Related topics

- [GitLab Duo CLI complete reference](https://gitlab.com/gitlab-org/editor-extensions/gitlab-lsp/-/blob/main/packages/cli/app/docs/cli-reference.md)
- [Customize GitLab Duo Agent Platform](by-subject/gitlab/user/gitlab-user-duo-agent-platform-customize.md)
- [Agent Skills](https://docs.gitlab.com/user/duo_agent_platform/customize/agent_skills.md)
