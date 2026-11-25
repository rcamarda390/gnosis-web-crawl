---
title: "MCP configuration reference: Environment-variable references"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use MCP configuration reference: Environment-variable references."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration-4.md
---

# MCP configuration reference

> Source: https://code.visualstudio.com/docs/agents/reference/mcp-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use MCP configuration reference: Environment-variable references.

## Environment-variable references

Portable configurations support environment variables independently of VS Code input prompts. Use ${NAME} to reference a value, or ${NAME:-default} for a non-secret default. Stdio servers can use references in command, args, and env values. HTTP servers can use them in header values.

Provide variables in the environment of the host that runs or connects to the server. For remote sessions, that is the remote host or container. Use the braced ${NAME} form for compatibility across the Copilot runtime and the VS Code MCP client, which treats bare $NAME as literal text.

You can edit environment variables and HTTP headers in the Copilot user [MCP configuration form](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-manage-mcp-servers.md). Enter references rather than literal credentials. The workspace-root form rejects ${...} expressions, so use Other Properties to edit references in the source .mcp.json instead. A form restriction does not mean that the Copilot runtime cannot read the reference.

Support for environment variables does not include envFile, input prompting, or a bridge to VS Code SecretStorage. For a worked example, see [Replace input prompts with environment variables](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

## Authentication and secrets

Authentication grants access to an external service. It is separate from trusting a server to start and approving individual tool calls.

| Server requirement | Copilot guidance |
|--------------------|------------------|
| Browser sign-in or OAuth | Follow the publisher's instructions and complete authorization when prompted. Use Authenticate in the session's server actions when offered. The editor coordinates authentication for Copilot sessions in VS Code; don't assume another client shares its saved credentials. |
| A pre-registered OAuth client | Use supported flat Copilot fields such as oauthClientId, not the editor format's nested oauth object. See the [Copilot CLI guidance](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers). |
| An API key or fixed token | Use environment-variable references if they meet your requirements. Provide credentials in the environment of the host that runs or connects to the server. |
| VS Code input prompts or an environment file | These are editor-managed options, not native Copilot configuration. Review the [migration limitations](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md). |

Do not commit tokens, passwords, or populated authentication headers. A personal configuration file is not a secret store.

The Copilot harness has no built-in MCP configuration option to forward a ${input:...} secret or read an existing VS Code SecretStorage value into an HTTP authentication header. OAuth can be an alternative when the server supports it, but it does not substitute a prompted API key. If your integration requires a static bearer token without environment variables or credentials in files, see the [migration FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md).

## Server naming conventions

Use a descriptive, unique name for each server you use together, such as github or database. Avoid whitespace and special characters. For multi-word names, use camelCase, such as uiTesting or githubIntegration.
