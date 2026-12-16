---
title: "Changelog: Upgrade notes"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/changelog
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Changelog: Upgrade notes."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-changelog.md
  - by-subject/agentmemory-site/general/agentmemory-site-changelog-3.md
---

# Changelog

> Source: https://www.agent-memory.dev/changelog · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Changelog: Upgrade notes.

## Upgrade notes

- Workspaces are opt-in. Existing personal memory stays separate. Give each client its own workspace token and grant team access explicitly. See [workspace setup](https://github.com/rohitg00/agentmemory/blob/main/docs/workspaces.md) (#1956, #1958).
- Check AGENTMEMORY_INJECT_CONTEXT before upgrading. Hooks now honor the value saved by the installer. Set it to true to inject recalled context (#1967).
- The viewer keeps the server secret in the current tab by default. Selecting Remember on this device saves it in browser local storage. Choose Forget saved secret to remove it (#1928).

## Added

- [Terminal plugins and extensions](https://github.com/rohitg00/agentmemory/blob/main/docs/plugins/terminal.md) let you save a project decision in Grok Build TUI, Kimi Code CLI, Qwen Code or legacy Gemini CLI and recall it in another client. Installation leaves background capture off (#1974).
- Local agents, cloud workers and scheduled bots can share project records over HTTP or MCP, with private and team scopes, leased jobs and separate workspace permissions (#1956, #1957, #1958).
- In the [cross-language handoff](https://github.com/rohitg00/agentmemory/tree/main/examples/workers), Python saves a decision, Go finds it after a restart and Rust reads it by ID (#1959).
- Workspace search can combine lexical and vector results and return supporting passages. Personal recall previews keep matching paths, commands and quoted phrases in view (#1955, #1959).
- POST /agentmemory/file-context returns structured file history in files alongside the existing Markdown context (#1921).
- Set AGENTMEMORY_WORKER_HEAP_MIB to a positive integer to limit the Compose worker's Node heap in MiB (#1912).
- The evaluation harness adds EnterpriseRAG-Bench and ATM-Bench, local hybrid retrieval for ATM-Bench, additional LongMemEval-S and LoCoMo reader modes and an [eight-suite workspace smoke test](https://github.com/rohitg00/agentmemory/blob/main/eval/README.md#test-workspaces-across-all-eight-benchmarks). The smoke test checks integration with local fixtures and stubs. It does not measure answer quality (#1908, #1909, #1910, #1911, #1912, #1913, #1914, #1915, #1916, #1920, #1960).

## Fixed

- The viewer distinguishes rejected credentials from connectivity failures, clears a rejected saved secret and reconnects when you enter a new one (#1928, reported in #1926 by @anotherdoesnm).
- Search logs omit query expansion input. Backups preserve access logs for observations and lessons, including when a restore resumes after interruption (#1966, #1968).
- Cleanup and consolidation process observations in bounded batches. The upgrade command skips unrelated package manifests (#1969, #1935).
- MemoryAgentBench uses an isolated tokenizer cache (#1971).

## Documentation

- Each client in the [agent directory](by-subject/agentmemory-site/general/agentmemory-site-agents.md) now has a shareable setup guide. Tools can read the same instructions in [Markdown](by-subject/agentmemory-site/general/agentmemory-site-agents.md) or [JSON](https://www.agent-memory.dev/agents.json) (#1974).
- Added [agent workflows](https://github.com/rohitg00/agentmemory/blob/main/INSTALL_FOR_AGENTS.md), the [workspace skill](https://github.com/rohitg00/agentmemory/blob/main/plugin/skills/agentmemory-workspaces/SKILL.md), Docker Sandbox instructions, research articles and an interactive benchmark explorer (#1933, #1918, #1963, #1972).

## [v0.9.35](https://www.agent-memory.dev/changelog\#v0.9.35)

Dec 6, 2026
