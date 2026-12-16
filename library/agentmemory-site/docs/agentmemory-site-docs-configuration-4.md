---
title: "Configuration: Behavior flags"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/configuration.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Configuration: Behavior flags."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-3.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-configuration-5.md
---

# Configuration

> Source: https://www.agent-memory.dev/docs/configuration.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Configuration: Behavior flags.

## Behavior flags

| Variable | Effect |
| - | - |
| AGENTMEMORY\_AUTO\_COMPRESS=true | Enable LLM-written observation compression; requires an active LLM provider, including the opt-in Agent SDK. Defaults to synthetic compression otherwise |
| AGENTMEMORY\_INJECT\_CONTEXT=true | Enable context injection from Claude-style session-start, pre-tool, and pre-compact hooks. The agent environment takes precedence over the installer setting in ~/.agentmemory/.env. Unset in both places means off |
| AGENTMEMORY\_ENRICH\_TIMEOUT\_MS | PreToolUse file-context lookup timeout in milliseconds (2000); set in the hook environment |
| CONSOLIDATION\_ENABLED=true | Run the 4-tier consolidation pipeline; enabled automatically with an LLM provider unless explicitly disabled |
| CONSOLIDATION\_DECAY\_DAYS | Age in days after which non-reinforced memories decay during consolidation (30) |
| GRAPH\_EXTRACTION\_ENABLED=true | Enable typed graph relations with an active LLM provider. The structural pass can use compressed observations at session end without this flag or an LLM |
| GRAPH\_EXTRACTION\_BATCH\_SIZE | Memories per graph-extraction batch (10) |
| AGENTMEMORY\_LLM\_NOTHINK=1 | Ask local reasoning models to skip their hidden thinking pass during graph extraction; faster, slight quality tradeoff |
| AGENTMEMORY\_REFLECT=true | Enable scheduled reflection; requires AGENTMEMORY\_SLOTS=true and an LLM provider |
| AGENTMEMORY\_DROP\_STALE\_INDEX=true | Drop the on-disk BM25 and vector index on startup if the dimension guard fires |
| AGENTMEMORY\_IMAGE\_EMBEDDINGS=true | Enable image embeddings when an image provider is present (experimental) |
Pi and OMP perform native recall independently of this hook flag. In their launch environment, AGENTMEMORY\_INJECT\_CONTEXT=1 enables optional file-context enrichment; see [Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md) and [Oh My Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-omp.md).

## Capture

Hooks send each observation to POST /agentmemory/observe with an event id. The server holds it in a capture inbox until it is stored, retries failures with backoff, and keeps completed ids for dedup. When the server is unreachable, hooks keep a local offline spool and send it later; agentmemory capture [--drain] and POST /agentmemory/capture/drain show and flush it. See [How it works](by-subject/agentmemory-site/docs/agentmemory-site-docs-how-it-works.md) for the full flow.
| Variable | Effect |
| - | - |
| AGENTMEMORY\_CAPTURE\_DEDUP\_HOURS | How long an accepted event id is remembered, so a replay after a timeout or restart is answered as a duplicate (168) |
| AGENTMEMORY\_CAPTURE\_EVENTS\_MAX | Max accepted event ids kept for dedup (100000) |
| AGENTMEMORY\_CAPTURE\_INBOX\_MAX | Max pending entries in the capture inbox before new observations are rejected with a retryable 503 (10000) |
| AGENTMEMORY\_CAPTURE\_RETRY\_INTERVAL\_MS | Base interval between dead-letter retries, with doubling backoff (10000) |
| AGENTMEMORY\_CAPTURE\_MAX\_ATTEMPTS | Retries before a failed capture becomes a dead letter shown on /agentmemory/status (5) |
| AGENTMEMORY\_CAPTURE\_SPOOL=false | Turn off the offline hook spool; on by default |
| AGENTMEMORY\_CAPTURE\_SPOOL\_DIR | Override the spool folder (default /capture-spool/) |
| AGENTMEMORY\_CAPTURE\_SPOOL\_MAX\_BYTES | Max size of one host's spool file (5 MiB) |
| AGENTMEMORY\_CAPTURE\_SPOOL\_MAX\_AGE\_HOURS | Drop spooled entries older than this (168) |
| AGENTMEMORY\_CAPTURE\_ALLOW | Comma or space list of tool names or globs; when set, only these are captured by hooks |
| AGENTMEMORY\_CAPTURE\_DENY | Extra tool names or globs for hooks to skip, added to the built-in memory\_\*, toolsearch, listmcpresources, fetchmcpresource |
| AGENTMEMORY\_CAPTURE\_OUTPUT\_MAX | Max characters of tool output kept per observation (8000) |
| AGENTMEMORY\_PRE\_COMPACT\_BUDGET | Token budget for PreCompact context; 0 disables (1500) |
