---
title: "Agent plugins in VS Code: Troubleshooting"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Agent plugins in VS Code: Troubleshooting."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins-6.md
---

# Agent plugins in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/agent-plugins.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Agent plugins in VS Code: Troubleshooting.

## Troubleshooting

### Plugin does not appear after installation

* Confirm that agent plugins are enabled: check that setting(chat.plugins.enabled) is set to true.
* Verify the plugin's name field follows the naming rules for its format. Agent Plugins 1.0 names use lowercase letters, numbers, hyphens, and periods. Legacy Copilot plugin names use lowercase letters, numbers, and hyphens. Slashes and colons aren't supported.
* Check that plugin.json is in a [recognized location](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

### Skills from a plugin do not load

* Open the SKILL.md file and check the name field in the YAML frontmatter. The name must be plain kebab-case without namespace prefixes (for example, test-runner, not myorg/test-runner). Invalid names cause the skill to be silently skipped.
* Make sure the skill directory name matches the name field in the SKILL.md frontmatter.

### Plugin version does not update

* In the Agent Customizations editor, select Plugins, then select Check for and Apply Updates (the refresh icon).
* If you maintain the plugin, review its [versioning and update requirements](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

### Plugin installation fails after retry

Retry the installation. VS Code validates marketplace repository caches and replaces incomplete or invalid caches automatically.

If installation still fails, review the error for an invalid repository, revision, or plugin path. If the source is valid and retry continues to fail, run Help: Report Issue. Don't delete or modify the internal plugin cache manually.

## Author a plugin

Use the [agent plugin authoring reference](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md) to create a package or inspect its configuration:

* Package structure: [Manifest fields](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md), [supported formats](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md), and [plugin environment variables](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

* Automation templates: [Package prompts and schedules](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

* MCP servers: [Server configuration, paths, and interaction with other servers](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

* Hooks: [Hook configuration, paths, and events](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-agent-plugin-reference.md).

## Related resources

* [Finding and installing plugins for GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/plugins-finding-installing)
* [GitHub Copilot CLI plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference)
