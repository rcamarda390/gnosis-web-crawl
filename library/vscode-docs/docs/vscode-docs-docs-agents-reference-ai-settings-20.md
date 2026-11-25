---
title: "AI settings reference: Agent skills settings"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/ai-settings.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use AI settings reference: Agent skills settings."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-19.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings-21.md
---

# AI settings reference

> Source: https://code.visualstudio.com/docs/agents/reference/ai-settings.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AI settings reference: Agent skills settings.

## Agent skills settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.useAgentSkills) <br/>Enable support for [agent skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) in VS Code. | true |
| setting(chat.agentSkillsLocations)<br/>Deprecated. Additional skill locations discovered by the editor and forwarded to Agent Host harnesses. Other clients do not inherit this setting. Move existing skills to [native harness locations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). | { ".agents/skills": true, ".github/skills": true, ".claude/skills": true, "~/.agents/skills": true, "~/.copilot/skills": true, "~/.claude/skills": true } |
| setting(github.copilot.chat.skillTool.enabled) _(Experimental)_<br/>Enable the dedicated skill tool for invoking [agent skills](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md). Required to run skills with [context: fork](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-skills.md) in a separate subagent context. | false |

## Observability settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(github.copilot.chat.otel.enabled) <br/>Enable [OpenTelemetry](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-monitoring-agents.md) emission for Copilot Chat agent interactions. | false |
| setting(github.copilot.chat.otel.exporterType) <br/>OTel exporter type: otlp-http, otlp-grpc, console, or file. | "otlp-http" |
| setting(github.copilot.chat.otel.otlpEndpoint) <br/>OTLP collector endpoint URL. | "http://localhost:4318" |
| setting(github.copilot.chat.otel.outfile) <br/>File path for JSON-lines output when using the file exporter type. | "" |
| setting(github.copilot.chat.otel.captureContent) <br/>Capture full prompt and response content in OTel spans. May include sensitive information. | false |
| setting(github.copilot.chat.otel.captureIdentity) <br/>Capture the authenticated account name, operating system username, and machine hostname in OTel data for Local harness sessions feature(local-harness). This is independent of content capture and may include sensitive information. | false |

## Customization marketplace settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.customizations.marketplace.enabled) _(Preview)_<br/>Show the unified [Browse page](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-overview.md) when a marketplace source is available. When disabled, discovery remains in the existing customization management pages. | true |
| setting(chat.customizations.copilotConnectors.enabled) feature(copilot-connectors)<br/>Control [Copilot connectors](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-copilot-connectors.md) in the unified marketplace and the availability of connected connector MCP servers in Copilot agent sessions. | true |

Organization policy forces both settings off when Editor preview features is disabled. See [organization and enterprise settings](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## Agent plugins settings

| Setting and Description | Default |
|------------------------|---------------|
| setting(chat.plugins.enabled)<br/>Enable or disable support for [agent plugins](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-agent-plugins.md). | false |
| setting(chat.plugins.marketplaces) _(Experimental)_<br/>Configure additional plugin marketplace Git repositories for discovering agent plugins. | ["github/copilot-plugins", "github/awesome-copilot"] |
| setting(chat.plugins.enabledPlugins)<br/>Plugin IDs to enable or disable. When [centrally managed through enterprise policy](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md), true force-enables a plugin, false force-disables it, and omitted plugins remain under normal user enablement. | {} |
| setting(chat.pluginLocations) _(Experimental)_<br/>Register locally cloned or downloaded agent plugins by mapping directory paths to an enabled or disabled state. | {} |
