---
title: "Installation: Docker"
category: docs
audience: agent
tags: ["atlassian-mcp"]
source_url: https://mcp-atlassian.soomiles.com/docs/installation.md
last_reviewed: 2026-11-25
verified_against: "mcp-atlassian.soomiles.com snapshot 2026-11-25"
task: "Use Installation: Docker."
relates_to:
  - by-subject/atlassian-mcp/docs/atlassian-mcp-docs-installation.md
---

# Installation

> Source: https://mcp-atlassian.soomiles.com/docs/installation.md · Verified against: mcp-atlassian.soomiles.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Installation: Docker.

## Docker

Docker provides an isolated environment and is recommended for production deployments or when you need specific version control.

```bash theme={null}
# Pull the latest image
docker pull ghcr.io/sooperset/mcp-atlassian:latest

# Run with environment variables
docker run --rm -i \
  -e JIRA_URL=https://your-company.atlassian.net \
  -e JIRA_USERNAME=your.email@company.com \
  -e JIRA_API_TOKEN=your_api_token \
  ghcr.io/sooperset/mcp-atlassian:latest
```

### IDE Configuration with Docker

```json theme={null}
{
  "mcpServers": {
    "mcp-atlassian": {
      "command": "docker",
      "args": [
        "run", "-i", "--rm",
        "-e", "CONFLUENCE_URL",
        "-e", "CONFLUENCE_USERNAME",
        "-e", "CONFLUENCE_API_TOKEN",
        "-e", "JIRA_URL",
        "-e", "JIRA_USERNAME",
        "-e", "JIRA_API_TOKEN",
        "ghcr.io/sooperset/mcp-atlassian:latest"
      ],
      "env": {
        "CONFLUENCE_URL": "https://your-company.atlassian.net/wiki",
        "CONFLUENCE_USERNAME": "your.email@company.com",
        "CONFLUENCE_API_TOKEN": "your_confluence_api_token",
        "JIRA_URL": "https://your-company.atlassian.net",
        "JIRA_USERNAME": "your.email@company.com",
        "JIRA_API_TOKEN": "your_jira_api_token"
      }
    }
  }
}
```

See [Configuration](by-subject/atlassian-mcp/docs/atlassian-mcp-docs-configuration.md) for more Docker options including environment files.

## pip

Install directly with pip for development or when you need the package in your Python environment:

```bash theme={null}
pip install mcp-atlassian

# Include this extra when PAC/WPAD proxy routing is enabled
pip install "mcp-atlassian[wpad]"

# Run the server
mcp-atlassian --help
```

## uv

If you're using [uv](https://docs.astral.sh/uv/) for package management:

```bash theme={null}
# Add to your project
uv add mcp-atlassian

# Include this extra when PAC/WPAD proxy routing is enabled
uv add "mcp-atlassian[wpad]"

# Run
uv run mcp-atlassian --help
```

## From Source

For development or contributing:

```bash theme={null}
git clone https://github.com/sooperset/mcp-atlassian.git
cd mcp-atlassian
uv sync --frozen --all-extras --dev
uv run mcp-atlassian --help
```

See [CONTRIBUTING.md](https://github.com/sooperset/mcp-atlassian/blob/main/CONTRIBUTING.md) for development setup details.
