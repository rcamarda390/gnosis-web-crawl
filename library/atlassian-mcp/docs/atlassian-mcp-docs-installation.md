---
title: "Installation"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/installation.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Installation."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-installation-2.md
---

# Installation

> Source: https://mcp-atlassian.soomiles.com/docs/installation.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installation.

> Install and configure MCP Atlassian using uvx, Docker, pip, or from source

MCP Atlassian can be installed using several methods. Choose the one that best fits your workflow.

## uvx (Recommended)

The simplest way to run MCP Atlassian without permanent installation using [uvx](https://docs.astral.sh/uv/guides/tools/):

```bash theme={null}
# Run directly (downloads on first use, cached for subsequent runs)
uvx mcp-atlassian --help

# Run with a specific Python version if needed
uvx --python=3.12 mcp-atlassian --help
```

## IDE Configuration with uvx

> [tab] Claude Desktop
>
> Edit your config file:
>
> * macOS: ~/Library/Application Support/Claude/claude_desktop_config.json
> * Windows: %APPDATA%\Claude\claude_desktop_config.json
> * Linux: ~/.config/Claude/claude_desktop_config.json
>
> ```json theme={null}
> {
>   "mcpServers": {
>     "mcp-atlassian": {
>       "command": "uvx",
>       "args": ["mcp-atlassian"],
>       "env": {
>         "CONFLUENCE_URL": "https://your-company.atlassian.net/wiki",
>         "CONFLUENCE_USERNAME": "your.email@company.com",
>         "CONFLUENCE_API_TOKEN": "your_confluence_api_token",
>         "JIRA_URL": "https://your-company.atlassian.net",
>         "JIRA_USERNAME": "your.email@company.com",
>         "JIRA_API_TOKEN": "your_jira_api_token"
>       }
>     }
>   }
> }
> ```

> [tab] Cursor
>
> Open Settings → MCP → + Add new global MCP server, then use the same JSON configuration.

## IDE Configuration with uvx (cont. 1)

> [tab] GitHub Copilot (VS Code and CLI)
>
> See also [the GitHub Copilot documentation](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-mcp-servers#editing-the-configuration-file).
>
> MCP server configuration can be stored in either of these files:
>
> * The global configuration file ~/.copilot/mcp-config.json (or $COPILOT_HOME/mcp-config.json).
>
> * A Workspace-specific configuration file named .mcp.json in the workspace root.
>   > IMPORTANT: Don't include secret tokens to this file if is committed in a repository. To avoid including secrets
>   > in the mcp-config.json file (for example, JIRA_PERSONAL_TOKEN), you can reference them with the ${NAME}
>   > syntax. All secrets you wish to reference must be added to the environment variables for your user and will then
>   > require a restart of the IDE to take effect.
>
> Both configuration files expect a top-level mcpServers object.
>
> ```json theme={null}
> {
>   "mcpServers": {
>     "mcp-atlassian": {
>       "type": "stdio",
>       "command": "uvx",
>       "args": ["mcp-atlassian"],
>       "env": {
>         "JIRA_URL": "https://jira.your-company.com",
>         "JIRA_PERSONAL_TOKEN": "${JIRA_PERSONAL_TOKEN}",
>         "CONFLUENCE_URL": "https://confluence.your-company.com",
>         "CONFLUENCE_PERSONAL_TOKEN": "${CONFLUENCE_PERSONAL_TOKEN}"
>       },
>       "tools": ["*"]
>     }
>   }
> }
> ```
