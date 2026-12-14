---
title: "agentmemory README: Programmatic access"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use agentmemory README: Programmatic access."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-16.md
  - by-subject/agentmemory/general/agentmemory-readme-18.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/README.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use agentmemory README: Programmatic access.

## Programmatic access

| What you want to do | Where to start |
| --- | --- |
| Save and search from any language | Authenticated REST with JSON |
| Give an agent memory tools | MCP server |
| Grant a cloud agent or scheduled bot private or team access | [Scoped workspace credentials](by-subject/agentmemory/docs/agentmemory-docs-workspaces.md) |
| Call the local memory functions directly | [Python client examples](https://github.com/rohitg00/agentmemory/blob/v0.9.36/examples/python/) |
| Register your own memory functions | [Python, Go and Rust workers](https://github.com/rohitg00/agentmemory/blob/v0.9.36/examples/workers/) |

Keep the iii engine socket private to trusted workers. Project and agent filters narrow search results. Use workspace credentials to enforce access permissions.

## From source

```bash
git clone https://github.com/rohitg00/agentmemory.git && cd agentmemory
npm install --legacy-peer-deps && npm run build && npm start
```

npm start launches the same local server as the installed CLI. Dependencies for automatic setup are listed under Install; the API and viewer bind to 127.0.0.1.

## Windows

agentmemory runs on Windows 10/11. WSL2 follows the Linux path and can install the pinned engine automatically. Native Windows also installs the pinned iii-engine v0.25.1 automatically: the CLI downloads the Windows ZIP, verifies its SHA-256 and extracts iii.exe into %USERPROFILE%\.agentmemory\bin. If that fails, download the matching archive from the [iii v0.25.1 release page](https://github.com/iii-hq/iii/releases/tag/iii%2Fv0.25.1), verify its checksum, and extract iii.exe into the same directory.

agentmemory connect <agent> works on native Windows. It writes the MCP server as cmd /c npx -y @agentmemory/mcp, because Windows cannot start npx without a shell, and it writes hook script paths as absolute paths with forward slashes, either quoted or passed as a separate argument, so a home folder with spaces is safe. Antigravity hooks cannot use quoted paths. When the install path has spaces, connect antigravity --with-hooks uses the Windows short (8.3) path. If the short path is not available, it prints the hook JSON to paste by hand, and the MCP wiring still applies. Run connect inside WSL only when the target agent is installed in that same WSL environment.

Standalone MCP only (no engine). If you only need MCP tools and do not need the REST API, viewer, or runtime services:

```powershell
npx -y @agentmemory/agentmemory@latest mcp
# or
npx -y @agentmemory/mcp
```

Diagnostics: Run agentmemory doctor or restart with --verbose. Use --port <N> or --instance <N> if the default ports are occupied. See the [upgrade guide](by-subject/agentmemory/docs/agentmemory-docs-upgrades-iii-0-25.md) for runtime compatibility and recovery.

<h2 id="deploy">Deploy</h2>

Self-host with Docker Compose or the platform templates below. Persistent memory and credentials live on the /data volume. Back up and reuse that volume when upgrading. See the [deployment guide](https://github.com/rohitg00/agentmemory/blob/v0.9.36/deploy/README.md) for authentication, network access, backups and migration.
