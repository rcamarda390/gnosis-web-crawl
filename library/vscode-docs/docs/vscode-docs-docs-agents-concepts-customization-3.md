---
title: "Understand agent customization: Which customizations reach a session"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/concepts/customization.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Understand agent customization: Which customizations reach a session."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-customization-2.md
---

# Understand agent customization

> Source: https://code.visualstudio.com/docs/agents/concepts/customization.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Understand agent customization: Which customizations reach a session.

## Which customizations reach a session

The harness determines which customization types, formats, and locations it supports. The workspace supplies project customizations, while personal configuration can differ across harnesses and machines. A customization available in one session isn't necessarily available in another.

Start with the [Agent Customizations editor](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) for the selected session. It shows discovered customizations, including disabled items. Switching sessions can change what appears. See [reuse customizations across harnesses](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) before adapting an existing setup.

For remote and multi-device workflows, the machine running the harness supplies its native configuration, and a connected client can contribute additional supported customizations. Reconnecting from another device doesn't replace the host's configuration, but client contributions can differ.

The diagram shows how user, workspace, organization-shared, and client-supplied customizations contribute to a session.

Diagram of two workspaces with user, workspace, and organization-shared customizations, plus instructions and tools supplied by a connected laptop to the selected frontend session.

For setup, see [manage customizations for remote sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## When available customizations are used

Enablement controls whether a customization is turned on globally, for a workspace, for a harness, or for a session, where those choices are supported. It doesn't change where the customization is stored.

Even when enabled, a customization isn't necessarily used for every request. Always-on instructions are included in each request, while conditional instructions depend on matching files or tasks. A skill is loaded when invoked or selected, and a tool is called when needed.

Editing a shared definition can affect other sessions that read it, even when the edit starts from one session's customization editor. See [what a change affects](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## Marketplaces and reusable customizations

You don't need to author every customization yourself. Marketplaces help you discover existing workflows and integrations from community publishers or your organization.

Plugin marketplaces are catalogs of plugins. Adding a marketplace makes its plugins available to browse. Installing a plugin makes its supported customizations available to your harness.

A marketplace is a discovery and distribution mechanism, not another customization type. Installed components keep their own activation rules. Review the publisher, included files, and setup requirements before installation, then test the result in your workflow.

The Agent Customizations editor provides a unified marketplace experience (Preview). Available sources depend on the harness and organization policy. See [discover and install existing customizations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md).

## Related resources

* [Customize agents for your workflow](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md)
* [Configure AI for your codebase](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-customize-copilot-guide.md)
