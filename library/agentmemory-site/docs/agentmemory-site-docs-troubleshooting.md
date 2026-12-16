---
title: "Troubleshooting"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/troubleshooting.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Troubleshooting."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting-2.md
---

# Troubleshooting

> Source: https://www.agent-memory.dev/docs/troubleshooting.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Troubleshooting.

> Ports, stop, auth, indexes, and the engine
Start with agentmemory status for health, memory counts, and active flags. Run agentmemory doctor --dry-run to inspect suggested fixes. Run agentmemory doctor to choose fixes interactively, or --all to apply available fixes without prompts. In a shell without a terminal, or with CI set, doctor never prompts: it lists the fixes and tells you to run agentmemory doctor --all. [Doctor checks](by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md) explains each check.

## Port map

| Port | What | Derivation |
| - | - | - |
| 3111 | REST API | --port N or III\_REST\_PORT |
| 3113 | Viewer | N+2 |
| 49134 | iii-engine WebSocket | N+46023 |
One --port flag derives these three ports when their environment overrides are unset. Viewer events use SSE on the REST port. --instance K is a shortcut for port 3111 + K\\*100, for side-by-side daemons.
Starting a second instance on an occupied port is refused: it would corrupt the running daemon's REST routing. Use the running instance, pick a different --instance, or agentmemory stop first.

## Common failures

> [accordion] Stop refuses a foreign engine
>
> AgentMemory requires the pinned iii 0.25.1 runtime and refuses to take ownership of an unrelated engine. Stop an older installation with its original CLI before replacing the package, using the same instance, port, and data-directory options. Then follow the [upgrade guide](https://github.com/rohitg00/agentmemory/blob/main/docs/upgrades/iii-0.25.md).
>
> stop, remove, and doctor restart fixes signal only a process verified as the iii engine or the agentmemory worker. A process known to be something else, such as Docker Desktop's com.docker.backend holding a published port, is never signalled, even with --force. --force only covers a PID whose identity cannot be read (for example a foreground worker started with extra arguments on macOS, where ps does not expose argument boundaries). If ownership cannot be verified, inspect the reported process and preserved lifecycle metadata instead of deleting it.
> [accordion] 401 on a hand-written request
>
> Auth is on by default: when AGENTMEMORY\_SECRET is unset, the server generates one into ~/.agentmemory/secret (mode 0600) on first start. Most bundled clients discover it for loopback calls. Hermes uses its own credential setup, and remote URLs require an explicit credential. Send the same value as a bearer token:
>
> ```bash theme={"dark"}
> # Default generated secret; use your configured value if you set one.
> read -r AGENTMEMORY\_SECRET < "$HOME/.agentmemory/secret"
> curl -H "Authorization: Bearer $AGENTMEMORY\_SECRET" http://localhost:3111/agentmemory/status
> ```
>
> The body on a rejected request is {"error":"unauthorized"}. Token comparison is timing-safe. An explicit AGENTMEMORY\_SECRET always wins over the generated file, and the viewer proxies the REST API with the secret already attached, so opening it in a browser keeps working either way.
> [accordion] 403 or 415 on a write request
>
