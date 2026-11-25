---
title: "agentmemory README: Windows"
category: general
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use agentmemory README: Windows."
relates_to:
  - by-subject/agentmemory/general/agentmemory-readme.md
  - by-subject/agentmemory/general/agentmemory-readme-14.md
  - by-subject/agentmemory/general/agentmemory-readme-16.md
---

# agentmemory README

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/README.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use agentmemory README: Windows.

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

Self-host with Docker Compose or the platform templates below. Persistent memory and credentials live on the /data volume. Back up and reuse that volume when upgrading. See the [deployment guide](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/README.md) for authentication, network access, backups and migration.

## Windows (cont. 1)

<p>
  <a href="https://fly.io/launch?repo=https://github.com/rohitg00/agentmemory"><img src="https://img.shields.io/badge/Deploy%20to-fly.io-8b5cf6?style=for-the-badge&logo=fly.io&logoColor=white" alt="Deploy to fly.io" /></a>
  <a href="https://railway.com/new/template?template=https%3A%2F%2Fgithub.com%2Frohitg00%2Fagentmemory"><img src="https://img.shields.io/badge/Deploy%20to-Railway-0B0D0E?style=for-the-badge&logo=railway&logoColor=white" alt="Deploy to Railway" /></a>
</p>

Render's one-click deploy button requires render.yaml at the repository root, which we deliberately keep clean. Use the Render Blueprint flow documented in [deploy/render/](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/render/README.md) to point at the in-repo blueprint manually.

Full setup details (HMAC capture, viewer SSH tunnel, rotation, backup,
cost floors) live in [deploy/](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/README.md):

- [deploy/fly](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/fly/README.md): single machine with
  auto_stop_machines = "stop"; cheapest idle.
- [deploy/railway](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/railway/README.md): Hobby plan flat fee,
  volume in the dashboard.
- [deploy/render](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/render/README.md): Blueprint flow,
  automatic disk snapshots on paid plans.
- [deploy/coolify](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/coolify/README.md): self-hosted on your
  own VPS via [Coolify](https://coolify.io/self-hosted); same Docker
  Compose stack, you own the host and the data.

REST uses port 3111; the viewer uses 3113. Keep both private or protect them with authentication and TLS. Platform-specific exposure settings and [legacy Docker migration](https://github.com/rohitg00/agentmemory/blob/HEAD/deploy/README.md#migrating-from-the-legacy-cli-docker-mode) are covered in the deployment guide.

<h2 id="why-agentmemory"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/tags/light/section-why.svg"><img src="assets/tags/section-why.svg" alt="Why agentmemory" height="32" /></picture></h2>

Project knowledge gets scattered across chats and instruction files. AgentMemory makes past decisions, fixes and lessons searchable from the agent you are using now.
