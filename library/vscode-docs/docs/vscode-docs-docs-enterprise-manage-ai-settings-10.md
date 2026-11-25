---
title: "Manage AI settings in enterprise environments: Enable or disable hooks (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage AI settings in enterprise environments: Enable or disable hooks (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-9.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings-11.md
---

# Manage AI settings in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/manage-ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage AI settings in enterprise environments: Enable or disable hooks (cont. 1).

## Enable or disable hooks (cont. 1)

> [!WARNING]
> Copilot policy hooks run on the host, outside the session sandbox. Keep their scripts in administrator-controlled locations. Do not promote a repository hook to a policy hook while retaining a workspace-controlled script path; that would run editable workspace code outside the sandbox. See [policy hooks and sandboxed sessions](https://docs.github.com/en/copilot/reference/hooks-reference#sandboxed-sessions).

Test failures and timeouts separately. The [Copilot command-hook reference](https://docs.github.com/en/copilot/reference/hooks-reference#exit-codes-for-command-hooks) documents timeouts as fail-open even for policy hooks. A requirement for complete audit coverage or fail-closed enforcement therefore needs more than the presence of a hook file.

<a id="deploy-hooks-through-managed-plugins"></a>

#### Restrict hook sources

Set ChatAllowManagedHooksOnly to allow hooks only from enterprise-managed sources and plugins that policy force-enables. Set ChatStrictPluginOnlyCustomization when you also need to block standalone user and workspace skills, agents, instructions, and MCP servers.

Plugin distribution is a separate decision. To force-enable plugins or govern marketplaces across supported Copilot clients, use the plugin controls in the [enterprise-managed settings reference](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings#enabledplugins).

## Manage agent plugins and marketplaces

Use the following policies to govern [agent plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md) and customization discovery in VS Code:

* ChatEnabledPlugins force-enables or force-disables named plugins.
* ChatExtraMarketplaces adds plugin marketplaces.
* ChatStrictMarketplaces restricts plugin installation to approved marketplace sources. An empty list blocks installation from all marketplaces.
* ChatCustomizationMarketplace controls the unified Browse discovery surface. When disabled, marketplace discovery remains available in the existing customization management pages.
* ChatCopilotConnectors controls connector discovery and whether connected connector MCP servers are available to Copilot sessions.

Plugins blocked by policy remain visible but appear disabled. In Customize > Plugins, policy-managed plugins are identified as managed by policy, and their toggles are locked. Marketplaces managed by policy are identified in the marketplace picker.

For cross-client plugin governance instead of VS Code-only policy, follow [Manage plugin marketplaces and plugins](https://docs.github.com/en/copilot/how-tos/administer-copilot/manage-for-enterprise/use-managed-settings/manage-plugin-marketplaces-and-plugins) to configure Copilot enterprise-managed settings.

Enterprise-managed plugin settings only require or block plugins. They don't set optional defaults.

For optional project-specific plugins, use [repository defaults](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). Members can turn off these defaults unless managed policy requires the plugin.

The enterprise-managed strictKnownMarketplaces setting also disables built-in marketplaces. Configure the permitted sources explicitly.
