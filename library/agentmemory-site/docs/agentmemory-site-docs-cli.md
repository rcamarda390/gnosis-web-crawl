---
title: "CLI"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/cli.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use CLI."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-cli-2.md
---

# CLI

> Source: https://www.agent-memory.dev/docs/cli.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use CLI.

> Every agentmemory subcommand

```bash theme={"dark"}
npx @agentmemory/agentmemory [command] [options]
```

| Command | What it does |
| - | - |
| (default) | Start a per-instance Worker Compose project with iii 0.25.1, the state and HTTP workers, AgentMemory, REST on 3111, and the viewer on 3113 |
| init | Copy the bundled .env.example to ~/.agentmemory/.env if absent |
| connect [agent] | Wire agentmemory into an installed agent. Reads JSON config files with comments or trailing commas (such as Zed's settings.json) and keeps existing settings. No argument opens an interactive picker. --all wires every detected agent, --dry-run previews, --force re-installs, --with-hooks adds capture hooks, and --with-mcp adds the full toolset to native integrations |
| status | Show connection status, memory count, flags, health, the Worker Compose workers, and which LLM and embedding providers are in use. For a managed engine, prints State store: <path> and exits 1 if state is kept in memory only. When a provider key is present without AGENTMEMORY_LLM_PROVIDER or EMBEDDING_PROVIDER, it prints the line to add |
| console | Show migration guidance for the retired engine console and the selected AgentMemory viewer URL |
| doctor | Interactive diagnostic and fixer. --all applies every fix without prompting, --dry-run shows what each fix would do. Without a terminal, or with CI set, it never prompts and points you at --all. It flags a provider key without a chosen provider, and a chosen provider without its key. See [Doctor checks](by-subject/agentmemory-site/docs/agentmemory-site-docs-doctor.md) |
| remove | Cleanly uninstall (pidfile, state, .env, binaries). --force skips confirmations, --keep-data keeps memory data |
| demo [--serve] | Seed sample sessions and show recall in action. --serve boots the server, runs the demo, and stops it in one command |
| upgrade | Upgrade local deps and the iii runtime, best effort |

## CLI (continued 1)

| Command | What it does |
| - | - |
| stop [--force] | Stop the managed Worker Compose project and its workers, preserving data. It waits up to 90 seconds for the workers. Only processes verified as the iii engine or the agentmemory worker are signalled; a process known to be something else (such as Docker Desktop's com.docker.backend) is never signalled, even with --force. --force only covers a PID whose identity cannot be read (for example a foreground worker started with extra arguments on macOS) |
| mcp | Start the stdio MCP shim. It proxies tools to a running daemon or uses its separate local fallback store; it does not start REST |
| capture [--drain] | Show capture health: the local offline spool and the server inbox (pending, retrying, dead letters). --drain sends spooled observations now. --json for machine output |
| compression | Inspect pending or failed compression with --session <id> or --project <name>. --retry explicitly retries using the configured model; --limit <N> bounds the batch and --json emits machine output |
| graph-index [status] | Inspect the graph index. migrate --allow-legacy-scan explicitly starts maintenance discovery; resume continues a sealed migration. --json emits machine output |
| import-jsonl [path] | Import Claude Code JSONL transcripts (default ~/.claude/projects). --max-files <N> overrides the scan cap (default 200, max 1000) |

## Global options

| Option | Effect |
| - | - |
| --verbose, -v | Show engine stderr, boot log, and diagnostic info |
| --reset | Wipe ~/.agentmemory/preferences.json and re-run onboarding |
| --tools all\|core | MCP tool visibility: full registry (54 entries, with six slot tools gated separately) or 9 core tools |
| --no-engine | Skip auto-starting iii-engine |
| --port <N> | Override the REST port. Viewer (N+2) and engine (N+46023) derive from it when their environment overrides are unset |
| --instance <N> | Shortcut for --port 3111 + N*100 to run daemons side by side. --instance 1 gives 3211/3213/49234. Max N is 50 |
| --data-dir <path> | State and generated Compose directory; takes precedence over AGENTMEMORY_DATA_DIR |
