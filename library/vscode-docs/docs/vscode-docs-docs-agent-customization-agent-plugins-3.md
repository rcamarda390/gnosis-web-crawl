---
title: "Agent plugins in VS Code: Share and install plugins with deep links"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugins in VS Code: Share and install plugins with deep links."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-4.md
---

# Agent plugins in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugins in VS Code: Share and install plugins with deep links.

## Share and install plugins with deep links

Plugin providers can create shareable deep links to help users register a marketplace or install a specific named plugin directly in VS Code.

> [!IMPORTANT]
> Agent plugins are distinct from VS Code extensions. To install an extension from the Visual Studio Marketplace, use vscode:extension/<publisher>.<extensionName> as described in [URL handling](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md).

#### Install a specific plugin

Use the chat-plugin/install route to add a marketplace (if not already registered) and install a specific named plugin:

```text
vscode://chat-plugin/install?source=<url-encoded-source>&plugin=<url-encoded-plugin-name>
```

Parameters:

* source (required): The remote marketplace source (for example, owner/repo or a Git repository URL).
* plugin (required): The exact plugin name declared in the plugin manifest (plugin.json). Do not include the @marketplace qualifier used by the CLI.

URL-encode parameter values (for example, / as %2F).

Example:

```text
vscode://chat-plugin/install?source=owner%2Frepo&plugin=plugin-name
```

When opened, VS Code asks the user to confirm adding the marketplace and installing the plugin. If confirmed, VS Code registers the marketplace, locates the plugin by name, installs it into the Copilot Agent Host session, and opens the Agent Customizations editor filtered to the plugin.

#### Add a plugin marketplace

To register a marketplace without installing any plugins, use the chat-plugin/add-marketplace route:

```text
vscode://chat-plugin/add-marketplace?ref=<url-encoded-source>
```

Example:

```text
vscode://chat-plugin/add-marketplace?ref=owner%2Frepo
```

When opened, VS Code prompts the user to confirm adding the marketplace. Adding a marketplace alone makes its plugins discoverable, but does not install any plugins automatically.

#### Deep link requirements and security

## Share and install plugins with deep links (cont. 1)

* Consent and security: Plugins can execute code via hooks or MCP servers. Deep links always prompt for explicit user confirmation before registering a marketplace or installing a plugin, and cannot bypass trust dialogs, workspace trust, or enterprise policies.
* Prerequisites: Plugin deep links require setting(chat.plugins.enabled) to be enabled and Copilot Agent Host support to be available. If no suitable session exists, VS Code prompts the user to create one.
* Insiders and web redirect: For VS Code Insiders, use the vscode-insiders:// scheme. To publish links on web pages or markdown badges, use the HTTPS redirect wrapper:

  ```text
  https://vscode.dev/redirect?url=vscode%3A%2F%2Fchat-plugin%2Finstall%3Fsource%3Downer%252Frepo%26plugin%3Dplugin-name
  ```

## Plugins installed by GitHub Copilot CLI

VS Code automatically discovers plugins that you install with the [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing) to enable you to use them also in VS Code. Discovered plugins from ~/.copilot/installed-plugins/ appear on the Plugins page of the Agent Customizations editor.

The CLI stores plugins under ~/.copilot/installed-plugins/<marketplace>/<plugin>/. Plugins installed directly from a Git URL (rather than from a marketplace) live under the _direct bucket, for example ~/.copilot/installed-plugins/_direct/github--moda-linter--copilot-plugin/.

## View installed plugins

In the Agent Customizations editor, select Plugins to view the plugins available to the selected harness. From this page, you can inspect, enable, disable, or uninstall plugins.

Select an installed plugin to open its details. Review its Plugin README and included customizations. Under Skills, select a skill to open its instructions.
