---
title: "Troubleshooting: Common failures (cont. 11)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/troubleshooting.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Troubleshooting: Common failures (cont. 11)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-5.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-7.md
---

# Troubleshooting

> Source: https://www.agent-memory.dev/docs/troubleshooting.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Troubleshooting: Common failures (cont. 11).

## Common failures (cont. 11)

> [accordion] Clients refuse a remote http\:// server
>
> With AGENTMEMORY_SECRET set and a non-loopback http:// AGENTMEMORY_URL, the CLI (status, doctor, and other commands), MCP REST proxy and @agentmemory/mcp, hooks, Claude Code plugin bridge, agentmemory-fs-watcher, and the OpenCode capture plugin refuse instead of sending the bearer token in clear text. status and doctor exit 1 up front, MCP calls return the error instead of falling back to the local store, and hooks drop the capture without queueing it. Put TLS in front of the server or use a loopback tunnel; see [Deployment](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md) and [Security](by-subject/agentmemory-site/docs/agentmemory-site-docs-security.md).

> [accordion] Windows: first start, console windows, and slow stop
>
> On first start the CLI downloads and verifies the pinned iii 0.25.1 engine and installs it into %USERPROFILE%\.agentmemory\bin without prompting. If the download fails, for example behind an unreachable proxy, it prints manual install steps and exits. With iii 0.25.0, users reported that each start also opens empty console windows for the engine and its workers, and agentmemory stop takes about a minute; both are tracked upstream in [iii-hq/iii#2430](https://github.com/iii-hq/iii/issues/2430). See [Windows and WSL](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md).

> [accordion] Old engine configuration no longer applies
>
> The CLI generates a [Worker Compose project](by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md). It no longer reads custom iii-config.yaml files or AGENTMEMORY_III_CONFIG, and the old builtin worker entries are not used. Keep supported settings in ~/.agentmemory/.env; a custom deployment needs its own Compose manifest.

## Common failures (cont. 12)

> [accordion] stop takes a few seconds, or reports a worker that survived SIGKILL
>
> The CLI asks Compose to stop its workers before shutting down the owning daemon. If a worker cannot stop, the CLI reports the failure and preserves lifecycle metadata. Inspect the reported process and <data dir>/compose/compose-daemon.log before removing files by hand; do not start a second runtime against the same state store.

> [accordion] MCP shim cannot reach the daemon
>
> The mcp command probes livez before proxying (timeout AGENTMEMORY_PROBE_TIMEOUT_MS, default 2000 ms). If it cannot reach the daemon, it can fall back to a separate local store. Point AGENTMEMORY_URL at a route the client can reach, and set AGENTMEMORY_FORCE_PROXY=1 to skip the probe and disable local fallback. AGENTMEMORY_DEBUG=1 traces the shim's decisions to stderr.
>
> If the shim exits unexpectedly, it records the error in mcp-crash.log in the data directory (default ~/.agentmemory) before it exits. The log is readable only by your user and rotates to mcp-crash.log.1 at 1 MiB. The shim saves its in-memory fallback store before it writes to stderr, so a host that stops reading stderr cannot lose that data.

> [accordion] Hooks stopped firing after an agentmemory upgrade
>
> User-scope hook installs (Claude Code, Codex, Droid, Antigravity CLI) reference absolute paths under the bundled plugin/ directory, and those paths embed the package version. Re-run agentmemory connect <agent> --with-hooks after every upgrade to refresh them.

## Common failures (cont. 13)

> [accordion] Circuit breaker open: LLM features silently degrade
>
> Every LLM provider sits behind a circuit breaker: 3 failures within a 60-second window opens it, LLM calls (compression, summarize, graph extraction) are skipped for 30 seconds, then one probe call decides whether it closes again. GET /health reports the live state under circuitBreaker (closed, open, or half-open, with failure counts and timestamps). An open breaker means the provider itself is failing — check the key, model name, and endpoint with agentmemory doctor rather than restarting; the breaker recovers on its own once calls succeed. While it's open, keyless paths (synthetic compression, BM25 and local-embedding search) keep working.
