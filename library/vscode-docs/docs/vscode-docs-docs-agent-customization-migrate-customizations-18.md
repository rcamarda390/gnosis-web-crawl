---
title: "Migrate customizations to the Copilot harness in VS Code: Can I keep using the Local harness while adapting my customiza"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Can I keep using the Local harness while adapting my customiza."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-17.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-19.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Can I keep using the Local harness while adapting my customiza.

## Can I keep using the Local harness while adapting my customizations?

Yes, when organization controls permit it, until its removal in February 2027. In the editor's Chat view, start a new session and select Local feature(local-harness) as the Session Target. Local harness availability and automatic Copilot harness selection depend on your settings and organization policies. See [Keep the Local harness available while migrating](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-harnesses.md).

Administrators can use the temporary vscode.temporaryDefaultToLocalHarness enterprise-managed setting, available from version 1.142. It keeps the Local harness available and suppresses automatic Copilot routing, but the Local harness does not enforce Copilot runtime-only sandbox and permission rules. It does not override vscode.temporaryAllowLocalHarness: false, available from version 1.143. Review the [administrator guidance and security caveat](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-manage-ai-settings.md).

## Why are MCP servers with input prompts missing?

Servers that require ${input:...} or ${command:...} variables are not forwarded from .vscode/mcp.json or profile mcp.json to the Copilot harness. The server's tools are therefore unavailable in the session. Resolving the prompt in a Local session first does not help: Copilot forwarding rejects these variables before resolving their values, including cached values.

Moving the same configuration to .mcp.json does not add input-prompt support. Migration converts eligible non-secret inputs to environment variables. For password inputs or other manual changes, see Replace input prompts with environment variables. Keep the original configuration until you have a supported authentication method and have verified the tools in a Copilot session. See [MCP input variables](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md) and the open reports [microsoft/vscode#334271](https://github.com/microsoft/vscode/issues/334271) and [microsoft/vscode#337311](https://github.com/microsoft/vscode/issues/337311).

## Can Copilot pass a prompted secret to an HTTP MCP server without an environment variable or a file?

There is no built-in MCP configuration option that passes a VS Code ${input:...} value or reads an existing SecretStorage value into an HTTP server's authentication header for the Copilot harness. Setting password: true on an input does not change this limitation.

If the server supports OAuth, use its supported authorization flow instead of configuring a static bearer token. OAuth is a separate authentication mechanism, not a way to forward a prompted API key. Authentication UI gaps are tracked in [microsoft/vscode#339960](https://github.com/microsoft/vscode/issues/339960).

If the server requires a fixed bearer token and your requirements exclude both environment variables and credentials in files, the Copilot harness has no equivalent built-in input-prompt workflow. Continue using Local for that integration while you evaluate supported authentication options. Do not replace the placeholder with a literal secret in either a shared or personal MCP file: personal files can also be read by tools and included in logs or other artifacts. See [Authentication and secrets](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-mcp-configuration.md).
