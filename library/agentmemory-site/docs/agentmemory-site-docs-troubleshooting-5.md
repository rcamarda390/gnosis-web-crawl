---
title: "Troubleshooting: Common failures (cont. 7)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/troubleshooting.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Troubleshooting: Common failures (cont. 7)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-4.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-6.md
---

# Troubleshooting

> Source: https://www.agent-memory.dev/docs/troubleshooting.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Troubleshooting: Common failures (cont. 7).

## Common failures (cont. 7)

> 3. Check that the REST port is free. If another process uses port 3111, stop it or start with --port .
> 4. If the output names the worker registry, see the next item.
> [accordion] Worker registry unavailable while resolving state/http
>
> The full message is Worker registry unavailable while resolving state/http; retry later or set AGENTMEMORY\_WORKER\_BIN\_DIR. The engine downloads the pinned state and http workers from the worker registry on the first start, and again after an upgrade that pins new worker versions. This message means that the download failed.
>
> \* Check the network, proxy, and firewall, then start again. Later starts use the workers that are already downloaded.
> \* On a machine without network access, set AGENTMEMORY\_WORKER\_BIN\_DIR to a folder that contains executable files named state and http. On Windows the folder path must not contain spaces. If the folder or one of the two files is missing, the start stops with AGENTMEMORY\_WORKER\_BIN\_DIR must contain executable state and http binaries.
> [accordion] Engine or worker did not become ready
>
> Re-run with --verbose and inspect /compose/compose-daemon.log. Defaults allow 120 seconds for the engine and 300 seconds for AgentMemory; AGENTMEMORY\_ENGINE\_READY\_TIMEOUT\_MS and AGENTMEMORY\_READY\_TIMEOUT\_MS can extend those deadlines, up to one hour. First startup also fetches pinned state and HTTP workers from the registry, so inspect download or worker errors before increasing a timeout. If the native binary cannot run on your platform, use the [Docker deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).
> [accordion] Waiting for the state worker at boot
>

## Common failures (cont. 8)

> On a cold start, or with a large store, the state worker can register its functions a few seconds after Compose reports it ready. AgentMemory waits up to 120 seconds for it before any boot read, logging Waiting for the state worker to register state::get and state::list while it waits and State worker ready after ms when it is done. The keyword index rebuild retries while the worker registers, so a slow start no longer leaves search partial or vector recovery paused until the next restart. If the wait runs out, check the state worker log under /compose-state.
> [accordion] LLM summaries stay off although a key is set
>
> A provider key alone never turns on LLM features. Choose the provider with AGENTMEMORY\_LLM\_PROVIDER (anthropic, openai, gemini, openrouter, or minimax) next to its key, and restart. Startup, agentmemory doctor, agentmemory status, and the viewer print the exact line to add when a key is present without a choice. Cloud embeddings work the same way with EMBEDDING\_PROVIDER. See [Configuration](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md).
> [accordion] State store is not persistent
>
> For a managed local engine, agentmemory status prints State store:  and exits 1, and agentmemory doctor reports state-store-not-persistent, when the engine is keeping state in memory only (the state adapter is not file-based, its file\_path is relative, or no store file appeared on disk after the flush window).
>
> Before restarting, export what the engine holds with GET /agentmemory/export, verify the backup, make the data directory writable, stop and start agentmemory, and restore with POST /agentmemory/import (strategy: "merge"). See [Doctor checks](by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md).
> [accordion] Clients refuse a remote http\:// server
>
