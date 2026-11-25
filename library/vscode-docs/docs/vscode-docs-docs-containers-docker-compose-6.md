---
title: "Use Docker Compose: Custom tasks"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/docker-compose.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Use Docker Compose: Custom tasks."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-docker-compose-5.md
---

# Use Docker Compose

> Source: https://code.visualstudio.com/docs/containers/docker-compose.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use Docker Compose: Custom tasks.

## Custom tasks

Rather than use command customization, you can also define a task like the following to invoke a docker-compose command. Please refer [custom task](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) for more detail on this option.

```json
{
    "type": "shell",
    "label": "compose-up-dev",
    "command": "docker-compose -f docker-compose.yml -f docker-compose.Common.yml -f docker-compose.dev.yml up -d --build",
    "presentation": {
        "reveal": "always",
        "panel": "new"
    }
}
```

## Next steps

- [Overview of Docker Compose in the Docker documentation](https://docs.docker.com/compose/)
- [Troubleshooting](by-subject/vscode-docs/docs/vscode-docs-docs-containers-troubleshooting.md)
