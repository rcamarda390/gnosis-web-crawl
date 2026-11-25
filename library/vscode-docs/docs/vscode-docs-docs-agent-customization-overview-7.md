---
title: "Customize agents for your workflow: Open customization pages with deep links"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/overview.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Customize agents for your workflow: Open customization pages with deep links."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-6.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview-8.md
---

# Customize agents for your workflow

> Source: https://code.visualstudio.com/docs/agent-customization/overview.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Customize agents for your workflow: Open customization pages with deep links.

## Open customization pages with deep links

You can also use chat-customizations/open URLs to navigate directly to a specific section in the Agent Customizations editor:

```text
vscode://chat-customizations/open?page=<page>&search=<query>
```

Parameters:

* page (required): The customization section to open. Supported values include:
  * discover: Opens the Customization Marketplace (Browse page). Requires setting(chat.customizations.marketplace.enabled).
  * agents: Opens the Custom Agents section.
  * skills: Opens the Agent Skills section.
  * instructions: Opens the Custom Instructions section.
  * hooks: Opens the Hooks section.
  * mcp-servers: Opens the MCP Servers section (also accepts mcp-server).
  * plugins: Opens the Agent Plugins section.
  * tools: Opens the Tools section.
  * migrations: Opens the Migrations review view.
* search (optional): A search query to pre-populate in the section's search field. URL-encode query values.

These links navigate within the selected session's customization context. They do not select a different session, install customizations, or bypass consent, workspace trust, or enterprise policies.

Examples:

* Open the plugins section:

  ```text
  vscode://chat-customizations/open?page=plugins
  ```

* Open skills filtered to "python":

  ```text
  vscode://chat-customizations/open?page=skills&search=python
  ```

* Open the Discover marketplace:

  ```text
  vscode://chat-customizations/open?page=discover
  ```

> [!NOTE]
> For VS Code Insiders, use the vscode-insiders:// scheme instead of vscode://. To share links on web pages or markdown badges, use the HTTPS redirect wrapper: https://vscode.dev/redirect?url=<url-encoded-vscode-URL>. For more information on URL handlers, see [URL handling](by-subject/vscode-docs/docs/vscode-docs-docs-configure-command-line.md).

## Manage canvas extensions

feature(canvases)

The Canvases section lists canvas extensions available to the active local Copilot session and groups them by source. For prerequisites, opening canvases, and managing extension enablement, see [Use canvases with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-canvases.md).

## Use customizations in a monorepo

In monorepo setups, you might open a subfolder of a repository rather than the repo root. For Local harness discovery feature(local-harness), enable setting(chat.useCustomizationsInParentRepositories) to also discover customizations from the parent repository. Other harnesses use their own discovery rules. See [nested project instructions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-custom-instructions-reference.md).

When this setting is enabled, VS Code walks up the folder hierarchy from each workspace folder until it finds a .git folder. If found, it collects customizations from all folders between the workspace folder and the repository root (inclusive). This applies to all customization types: always-on instructions (copilot-instructions.md, AGENTS.md, CLAUDE.md), file-based instructions, prompt files, custom agents, agent skills, and hooks.

For example, consider the following monorepo structure:

```text
my-monorepo/              # repo root (has .git folder)
├── .github/
│   ├── copilot-instructions.md
│   ├── instructions/
│   │   └── style.instructions.md
│   ├── prompts/
│   │   └── review.prompt.md
│   └── agents/
│       └── reviewer.agent.md
├── packages/
│   └── frontend/          # opened as workspace folder
│       └── src/
```

If you open only packages/frontend/ in VS Code and enable the setting, VS Code discovers the customization files at the repo root, such as copilot-instructions.md, style.instructions.md, review.prompt.md, and reviewer.agent.md.

Conditions for parent repository discovery:

* The workspace folder does not contain a .git folder (it is not itself a repository root).
* A parent folder contains a .git folder.
* The parent repository folder is [trusted](by-subject/vscode-docs/docs/vscode-docs-docs-editing-workspaces-workspace-trust.md). VS Code prompts you to trust the parent folder when the workspace is opened.

> [!NOTE]
> The setting(chat.useCustomizationsInParentRepositories) setting is disabled by default.
