---
title: "Migrate customizations to the Copilot harness in VS Code: Check MCP values before migration"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Migrate customizations to the Copilot harness in VS Code: Check MCP values before migration."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-migrate-customizations-5.md
---

# Migrate customizations to the Copilot harness in VS Code

> Source: https://code.visualstudio.com/docs/agent-customization/migrate-customizations.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Migrate customizations to the Copilot harness in VS Code: Check MCP values before migration.

## Check MCP values before migration

Use the following table to decide whether a server can migrate automatically and what to review.

| Source configuration | Migration result | What to do |
|----------------------|------------------|------------|
| Standard command, args, env, url, and headers values | Migrates automatically and adds tools: ["*"] | Inspect the server's tools. Replace * with the specific tools Copilot should invoke when you do not want every server tool available. |
| ${workspaceFolder}, ${workspaceRoot}, ${workspaceFolderBasename}, ${workspaceRootFolderName}, ${cwd}, or ${pathSeparator} | Migrates after VS Code resolves the variable and writes its current value | Review the resulting value before you share the destination file or use it on another machine. |
| gallery, version, dev, or sandboxEnabled | Migrates with changes and removes these properties | Review the migration warning. Decide how to handle updates, development behavior, or sandboxing after migration. |
| Eligible non-password promptString or pickString inputs declared in the same source file | Migrates to environment-variable references | Review the generated variable names and defaults. Stdio entries can include default or empty values in env. HTTP entries use references in URLs or headers. |
| Password inputs, command inputs, ${command:...}, or other unsupported variables | Does not migrate automatically | If environment variables meet your requirements, replace the input with an environment-variable reference. Do not copy a resolved secret into the MCP file. |
| ${config:...} | Eligible setting references migrate to environment-variable entries based on the effective setting values | Review generated values before sharing the file. Unlike an environment-variable reference, this conversion can write setting values into the destination configuration. |

## Check MCP values before migration (cont. 1)

| Source configuration | Migration result | What to do |
|----------------------|------------------|------------|
| ${env:NAME} | Eligible references migrate automatically to ${NAME} | The reference is preserved without writing the resolved environment value. Define the variable in the environment of the host that runs or connects to the server. |
| cwd | Does not migrate automatically | Add cwd manually only when the server requires it, and verify the path on the machine where the agent runs. |
| envFile | Does not migrate automatically | Export the required variables in the environment used to start the agent and reference them from env. Do not copy secret values into the MCP file. |
| SSE transport | Does not migrate automatically | Use type: "sse" only when the server does not support Streamable HTTP. SSE is deprecated. |
| A VS Code oauth object | Does not migrate automatically | Remove the nested object to use OAuth discovery, or translate supported client settings to the flat Copilot OAuth fields. Authenticate when Copilot prompts you. |
| Environment variables with null values | Does not migrate automatically | Remove the entry or provide a supported value. |
| Additional VS Code-specific properties | Does not migrate automatically | Remove or replace the unsupported property before you retry. |
| A different server with the same name in the destination or another workspace root | Migration stops without changing the source | Rename or remove the conflicting server, and then retry. |

Input variables need special attention. The VS Code MCP format can prompt for values such as API keys through ${input:api-key}. The Copilot MCP format does not use this input flow. Migration converts eligible non-secret inputs to environment variables, but password and command inputs require manual changes.
