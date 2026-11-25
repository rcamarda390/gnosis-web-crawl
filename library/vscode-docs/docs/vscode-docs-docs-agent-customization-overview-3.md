---
title: "Customize agents for your workflow: Discover and install existing customizations (Preview)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize agents for your workflow: Discover and install existing customizations (Preview)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-4.md
---

# Customize agents for your workflow

> Source: https://code.visualstudio.com/docs/agent-customization/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize agents for your workflow: Discover and install existing customizations (Preview).

## Discover and install existing customizations (Preview)

Use the customization marketplace to find a workflow or integration you can reuse instead of building it from scratch. The unified Browse page in the Agent Customizations editor brings together available sources, including plugin marketplaces, GitHub Feed, and Copilot connectors feature(copilot-connectors).

The list of available sources and installation actions depends on the selected harness and organization policy.

You can install an individual skill or a plugin that bundles related customizations, such as skills, custom agents, hooks, and MCP servers. For a service integration, find an MCP server or connect a supported service without server setup.

To find and install a customization:

1. Open the Agent Customizations editor and select Browse.

1. Use the source menu to browse all sources or select a specific available source, such as GitHub Feed or an individual plugin marketplace.

1. Search by name or use a type filter, such as @type:skill or @type:mcp.

1. Select an item and review its publisher, source, installation details, and any setup requirements.

1. Select Install and choose a scope when prompted for a destination. For Copilot connectors feature(copilot-connectors), select Connect and complete authorization instead.

If your team shares plugins through another marketplace, select Configure Marketplaces from the source menu to [add or manage plugin marketplaces](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). Adding a marketplace makes its plugins available to browse. It doesn't install them.

## Discover and install existing customizations (Preview) (cont. 1)

After installation, complete any publisher setup and verify the customization with a representative task. For type-specific guidance, see [install a skill](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md), [install a plugin](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md), or [find an MCP server](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-mcp-servers.md).

## Marketplace availability

The Browse page appears when a marketplace source is available. Marketplace discovery is enabled by default with setting(chat.customizations.marketplace.enabled).

If Browse isn't available, check that the setting is enabled and your organization permits Editor preview features. Disabling that policy forces the unified Browse experience and Copilot connectors off. See [organization and enterprise settings](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

The experimental GitHub Feed source is enabled by default for harnesses that provide marketplace search. Local sessions don't provide this source, and organization policy can restrict access. Use the setting(chat.customizations.marketplace.sources.publicFeed.enabled) setting to show or hide this source. For plugin discovery without the unified Browse page, follow the [plugin installation guide](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md).
