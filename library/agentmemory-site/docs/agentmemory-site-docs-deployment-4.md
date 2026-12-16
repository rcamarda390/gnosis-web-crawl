---
title: "Deployment: Windows and WSL"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/deployment.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Deployment: Windows and WSL."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment-3.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment-5.md
---

# Deployment

> Source: https://www.agent-memory.dev/docs/deployment.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Deployment: Windows and WSL.

## Windows and WSL

agentmemory runs on native Windows 10, Windows 11, and Windows Server 2019 or later. On first start the CLI downloads the pinned iii 0.25.1 zip, checks its SHA-256, and extracts iii.exe into %USERPROFILE%\.agentmemory\bin with the system tar.exe, falling back to PowerShell Expand-Archive. It does not prompt, so it also works from a hidden launcher or a scheduled task. When HTTPS\_PROXY or HTTP\_PROXY is set, the download uses the system curl.exe. If the download fails, the CLI prints manual install steps and exits.
> [!WARNING]
>
> Two Windows behaviors were reported with iii 0.25.0 and are tracked upstream in [iii-hq/iii#2430](https://github.com/iii-hq/iii/issues/2430): each start opens empty console windows for the engine and its workers, which close on stop, and agentmemory stop takes about a minute because each worker waits out its stop timeout.
For manual MCP and hook setup, PowerShell syntax, and file locations, see [Windows setup](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-windows.md). WSL2 and the Docker deployment remain alternatives; paths like ~/.agentmemory resolve under the user running the daemon.
Under WSL2, run the daemon inside the distro. WSL2 forwards localhost, so Windows-side agents reach it at http://localhost:3111 without extra configuration. The one split to avoid: agentmemory connect edits the config files of the agents in the environment where it runs, so run it inside WSL for agents installed in WSL and on Windows for agents installed on Windows, with AGENTMEMORY\_URL pointing at the one daemon.

## Storage backend: file or Redis

agentmemory stores data in a key-value store. It does not use SQLite, Postgres, or another SQL database, and you cannot point it at one. The state registry worker defaults to a file-based KV store, the right choice for a single-user local install. Despite its name, state\_store.db in the data directory is a folder that holds one binary file for each group of records. It is not a SQLite file, so SQLite tools cannot open it. To read your data, use the [viewer](by-subject/agentmemory-site/docs/agentmemory-site-docs-viewer.md), the REST API, or a [JSON export](by-subject/agentmemory-site/docs/agentmemory-site-docs-exports.md).
A shared daemon with several concurrent writers can switch to Redis instead:
```env theme={"dark"}
# ~/.agentmemory/.env
AGENTMEMORY\_STATE\_BACKEND=redis
AGENTMEMORY\_REDIS\_URL=redis://localhost:6379
```
AGENTMEMORY\_STATE\_BACKEND defaults to file. The pinned state worker's Redis client supports only plain redis://, not rediss://, so point it at a local Redis or one on a private network you trust, or run an encrypted tunnel to it. Use one Redis server per --instance: the engine's key prefixes are fixed, so two instances sharing one Redis overwrite each other's data. Switching backends starts from an empty store; nothing copies data across automatically, so [export](by-subject/agentmemory-site/docs/agentmemory-site-docs-exports.md) from the backend you're leaving and import into the one you're moving to.

## Where the data lives

CLI configuration, the private engine binary, the generated secret (mode 0600), connector backups, and the standalone fallback store remain under ~/.agentmemory. State, indexes, and generated Compose files live in the resolved data directory; --data-dir takes precedence over AGENTMEMORY\_DATA\_DIR. Keep the capture spool and any custom SNAPSHOT\_DIR in your backup as well.
Stop the daemon before copying its data directory and ~/.agentmemory. Preserve the secret so already-connected clients keep authenticating. [Git snapshots](by-subject/agentmemory-site/docs/agentmemory-site-docs-exports.md) cover selected memory state, not the complete runtime directory or credentials. Existing file state remains at state\_store.db; the engine upgrade does not convert or delete it.
