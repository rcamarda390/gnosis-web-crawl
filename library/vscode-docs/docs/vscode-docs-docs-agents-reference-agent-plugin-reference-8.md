---
title: "Agent plugin authoring reference: Local plugin registration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugin authoring reference: Local plugin registration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference-9.md
---

# Agent plugin authoring reference

> Source: https://code.visualstudio.com/docs/agents/reference/agent-plugin-reference.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugin authoring reference: Local plugin registration.

## Local plugin registration

To register an existing development directory without installing it, use setting(chat.pluginLocations) (Experimental). This setting maps plugin directory paths to an enabled or disabled state. Set a value to true to enable the plugin, or false to keep it registered but disabled.

For example, merge this property into settings.json, replacing the paths with directories on your machine:

```json
{
    "chat.pluginLocations": {
        "/path/to/my-plugin": true,
        "/path/to/another-plugin": false
    }
}
```

To install a plugin from a local folder instead, follow [Install a plugin from source](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md).

For a remote workspace, add this setting in Remote settings and use paths on the remote machine or inside the container. See [Use plugins in remote windows](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md).

## Workspace plugin settings

Projects can configure plugin recommendations in .claude/settings.json or repository defaults in .github/copilot/settings.json:

* extraKnownMarketplaces: registers additional marketplaces for the project. These marketplaces appear among the available sources in the Agent Customizations editor.
* enabledPlugins: lists plugins that should be enabled by default.

For example:

```json
{
    "extraKnownMarketplaces": {
        "company-tools": {
            "source": {
                "source": "github",
                "repo": "your-org/plugin-marketplace"
            }
        }
    },
    "enabledPlugins": {
        "code-formatter@company-tools": true
    }
}
```

The marketplace key, company-tools in this example, must match the name in the marketplace's marketplace.json. Plugin identifiers use <plugin>@<marketplace>, not the marketplace repository name. Keep marketplace names stable so shared settings continue to refer to the same plugins.

For the differences between Local recommendations, Copilot repository defaults, and enterprise policy, see [workspace plugin recommendations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md).

## Plugin management commands

In a Copilot harness session, enter /plugin  to view completions for plugin and marketplace operations.

> [!NOTE]
> The /plugin commands and the Agent Customizations editor currently use separate plugin inventories. Manage a plugin from the interface where you installed it.

| Command | Purpose |
|---------|---------|
| /plugin list | List installed plugins and their status. |
| /plugin install <source> | Install a plugin from a marketplace or Git repository. |
| /plugin update <plugin> | Update an installed plugin. |
| /plugin enable <plugin> | Enable an installed marketplace plugin. |
| /plugin disable <plugin> | Disable an installed marketplace plugin. |
| /plugin uninstall <plugin> | Remove an installed plugin. |
| /plugin marketplace list | List included and registered marketplaces. |
| /plugin marketplace browse <name> | Browse the plugins in a marketplace. |
| /plugin marketplace add <source> | Add a marketplace from a Git repository. |
| /plugin marketplace update [name] | Update one marketplace or all registered marketplaces. |
| /plugin marketplace remove <name> [--force] | Remove a registered marketplace. Use --force if plugins from the marketplace are installed. |

Marketplace plugins use the qualified identity <plugin>@<marketplace>. Use this identity when plugins in multiple marketplaces have the same name. Command completion suggests valid marketplace and plugin identities for each operation.

Plugins installed directly from a Git repository can be updated or uninstalled, but they can't be enabled or disabled through these commands. To stop using a directly installed plugin, uninstall it. Included and centrally managed marketplaces can't be removed.
