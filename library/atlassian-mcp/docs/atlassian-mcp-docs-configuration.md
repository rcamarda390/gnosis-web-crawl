---
title: "Configuration"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/configuration.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Configuration."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration-2.md
---

# Configuration

> Source: https://mcp-atlassian.soomiles.com/docs/configuration.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configuration.

> Configure MCP Atlassian for Claude Desktop, Cursor, Windsurf, and VS Code with environment variables

This guide covers IDE integration, environment variables, and advanced configuration options.

## Configuration File Locations

| IDE | Location |
| - | - |
| Claude Desktop (Windows) | %APPDATA%\Claude\claude_desktop_config.json |
| Claude Desktop (macOS) | ~/Library/Application Support/Claude/claude_desktop_config.json |
| Claude Desktop (Linux) | ~/.config/Claude/claude_desktop_config.json |
| Cursor | Settings → MCP → + Add new global MCP server |
| VS Code with GitHub Copilot | ~/.copilot/mcp-config.json or .mcp.json in a workspace root. See [Installation](by-subject/atlassian-mcp/docs/atlassian-mcp-docs-installation.md). |

## Basic Configuration (uvx)

```json theme={null}
{
  "mcpServers": {
    "mcp-atlassian": {
      "command": "uvx",
      "args": ["mcp-atlassian"],
      "env": {
        "JIRA_URL": "https://your-company.atlassian.net",
        "JIRA_USERNAME": "your.email@company.com",
        "JIRA_API_TOKEN": "your_api_token"
      }
    }
  }
}
```

## Docker with Environment File

```json theme={null}
{
  "mcpServers": {
    "mcp-atlassian": {
      "command": "docker",
      "args": [
        "run", "--rm", "-i",
        "--env-file", "/path/to/your/mcp-atlassian.env",
        "ghcr.io/sooperset/mcp-atlassian:latest"
      ]
    }
  }
}
```

## Server/Data Center Configuration

```json theme={null}
{
  "mcpServers": {
    "mcp-atlassian": {
      "command": "uvx",
      "args": ["mcp-atlassian"],
      "env": {
        "JIRA_URL": "https://jira.your-company.com",
        "JIRA_PERSONAL_TOKEN": "your_pat",
        "JIRA_SSL_VERIFY": "false",
        "CONFLUENCE_URL": "https://confluence.your-company.com",
        "CONFLUENCE_PERSONAL_TOKEN": "your_pat",
        "CONFLUENCE_SSL_VERIFY": "false"
      }
    }
  }
}
```

For mTLS, replace the personal token variables with client certificate variables. Use a combined certificate-and-private-key PEM in *_CLIENT_CERT, or use *_CLIENT_CERT and the matching *_CLIENT_KEY for separate files:

```json theme={null}
{
  "mcpServers": {
    "mcp-atlassian": {
      "command": "uvx",
      "args": ["mcp-atlassian"],
      "env": {
        "JIRA_URL": "https://jira.your-company.com",
        "JIRA_CLIENT_CERT": "/etc/mcp-atlassian/jira-client-cert.pem",
        "JIRA_CLIENT_KEY": "/etc/mcp-atlassian/jira-client-key.pem",
        "CONFLUENCE_URL": "https://confluence.your-company.com/wiki",
        "CONFLUENCE_CLIENT_CERT": "/etc/mcp-atlassian/confluence-client-combined.pem"
      }
    }
  }
}
```

JIRA_CLIENT_CERT and CONFLUENCE_CLIENT_CERT can point to combined PEM files. If the private key is separate, set JIRA_CLIENT_KEY or CONFLUENCE_CLIENT_KEY as appropriate. Encrypted private keys aren't supported by the requests library, so decrypt them before starting MCP Atlassian instead of setting JIRA_CLIENT_KEY_PASSWORD or CONFLUENCE_CLIENT_KEY_PASSWORD.

## Single Service Configuration

> [tab] Confluence Only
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
>         "CONFLUENCE_API_TOKEN": "your_api_token"
>       }
>     }
>   }
> }
> ```

> [tab] Jira Only
>
> ```json theme={null}
> {
>   "mcpServers": {
>     "mcp-atlassian": {
>       "command": "uvx",
>       "args": ["mcp-atlassian"],
>       "env": {
>         "JIRA_URL": "https://your-company.atlassian.net",
>         "JIRA_USERNAME": "your.email@company.com",
>         "JIRA_API_TOKEN": "your_api_token"
>       }
>     }
>   }
> }
> ```
