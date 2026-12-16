---
title: "Deployment: Clean uninstall"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/deployment.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Deployment: Clean uninstall."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment-4.md
---

# Deployment

> Source: https://www.agent-memory.dev/docs/deployment.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Deployment: Clean uninstall.

## Clean uninstall

```bash theme={"dark"}
agentmemory remove
```

This reads the connect manifest, shows a plan of exactly what it will undo (agent connections, the engine binary, pidfile, backups), then executes step by step, so wired clients don't keep pointing at a daemon that no longer exists. Two things always get a separate confirmation, even with --force: .env (it holds your API keys) and the memory data directory, which is kept by default. --keep-data skips all user data in one flag. Reinstalling later is the same npx command; memories survive as long as the data directory does.
