---
title: "Changelog: Fixed"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Fixed."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-10.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-12.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Fixed.

## Fixed

- Search: saved memories are no longer capped at three per search (#1696). Evicted memories leave the search indexes (#1601 by @DimitriChrysafis). Boot detects historical gaps in a partially embedded vector index (#1687 by @mvanhorn). CLIP text queries use the CLIP text tower, so text-to-image search returns matching images (#1250 by @anhtahaylove).
- Hooks: PreToolUse sends its context in the hook envelope, so the model sees it (#1693). Enrichment is scoped to the current project (#1220 by @devon3000). The Claude Code SessionEnd hook has time to finish (#1692). Captured text is redacted before it is cut to length, and compound secret key names are redacted (#1695, #1701). Cursor subagent stop type and summary fields are mapped (#1684 by @mothieras).
- Providers: placeholder keys such as sk-... count as unset when agentmemory picks the LLM provider (#1588 by @dmazhukov). A success clears the circuit breaker failure count (#1350 by @redeye1011), and content-filter rejections no longer open the breaker (#1277 by @dKaulig).
- The MCP shim waits 190 s for proxied calls instead of 15 s, past the server's 180 s limit, so long consolidate and reflect calls finish (#1691). memory_action_create records the creating agent (#1697).
- Consolidation keeps provenance and version heads across retries, and saved pattern memories reach the procedural tier (#1545, #1690). Reflection bounds its evidence and insight responses and keeps other projects' crystals out of a scoped reflection (#1544).
- health reports CPU relative to the machine's cores, not one core (#1286 by @DanielCarmingham).
- agentmemory demo stops the Compose workers it started on Windows (#1688 by @Mike-Animal-Counseling). Generated Compose values keep newlines (#1708 by @zhichao-poper).
- Fresh installs retry the iii engine download up to three times within two minutes on network errors, timeouts and HTTP 408, 429 and 5xx responses, and wait as long as Retry-After asks (#1719).

## Fixed (cont. 1)

- agentmemory connect honors CLAUDE_CONFIG_DIR for Claude Code detection, MCP configuration and hooks (#1703 by @mothieras).

## Infrastructure

- @agentmemory/pi 0.1.1 and @agentmemory/fs-watcher 0.2.0 (#1683). GitHub Actions bumps (#967, #1473). Config reference env count regenerated (#1705). The Windows release gate fails when its leftover-process query fails (#1711), and the CLIP tests check both towers (#1712). The release gate runs the packed package on Linux x64 and arm64, macOS arm64 and Intel, and Windows x64 and arm64 (#1716).

## [v0.9.32](https://www.agent-memory.dev/changelog\#v0.9.32)

Nov 4, 2026

## Upgrade notes

- Breaking: an API key alone no longer turns on an outside provider. LLM summaries, compression, consolidation and reflection run only when AGENTMEMORY_LLM_PROVIDER names anthropic, openai, gemini, openrouter or minimax and that provider's key is set. AGENTMEMORY_ALLOW_AGENT_SDK=true stays the other route. Cloud embeddings run only when EMBEDDING_PROVIDER names the provider; EMBEDDING_PROVIDER=local stays on-device, and unset means BM25 and graph search only. If a key is present without a choice, boot, doctor, status and the viewer name the exact line to add (#1664).
- OPENAI_API_KEY_FOR_LLM is removed. Set AGENTMEMORY_LLM_PROVIDER instead (#1664).
- Hooks send nothing to a remote http:// server. A non-loopback AGENTMEMORY_URL must use HTTPS; captures for a plain-HTTP remote server are dropped, not spooled. The secret is sent only to loopback or HTTPS addresses (#1664).
- The PreCompact hook prints stored memory only with AGENTMEMORY_INJECT_CONTEXT=true, the same gate as SessionStart (#1664).
- The Claude Code plugin asks for the server URL and secret through plugin settings. The secret is kept in the system credential store. The Devin plugin no longer forwards AGENTMEMORY_SECRET from the environment (#1664).
