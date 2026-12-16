---
title: "For AI agents"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/for-agents.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use For AI agents."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-for-agents-2.md
---

# For AI agents

> Source: https://www.agent-memory.dev/docs/for-agents.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use For AI agents.

> A step-by-step playbook a coding agent follows to install AgentMemory, connect itself, and verify one save and recall.

This page is written for a coding agent. A person can start it with one prompt:

```text theme={"dark"}
Set up agentmemory for me. Fetch https://agent-memory.dev/docs/for-agents.md and follow it.
```

You are the agent. Run each step in order. Compare each result with the Expect line. If a step fails two times, stop and report the step, the exact command, and the error with credentials and private data removed.

These steps are for macOS and Linux. On native Windows, stop after step 1 and send the user to the [Quickstart](by-subject/agentmemory-site/docs/agentmemory-site-docs-quickstart.md).

## Rules

* Do not print, log, or paste the secret from ~/.agentmemory/secret. Do not send it to any host other than localhost.
* Do not send memory data or the secret to another machine. A remote AgentMemory server must use an https:// URL. Hooks drop captures for a remote http:// URL.
* Do not set AGENTMEMORY_LLM_PROVIDER, EMBEDDING_PROVIDER, or any provider API key unless the user asks. LLM features stay off until AGENTMEMORY_LLM_PROVIDER names a provider. Keyword recall works without them.
* Do not expose ports 3111 or 3113 to the network. Do not edit firewall or router settings.
* Do not run agentmemory stop or agentmemory remove at the end. The server must keep running.
* Use --instance <N> for a second server, not --port alone.

## 1. Check prerequisites

```bash theme={"dark"}
node -v
command -v npx curl sh tar
```

Expect: Node.js v20 or newer, and a path for each command.

## 2. Find out which agent you are

Find the exact client in the [Markdown directory](by-subject/agentmemory-site/general/agentmemory-site-agents.md) or [JSON catalog](https://www.agent-memory.dev/agents.json). Choose one setup path.

* [Grok Build TUI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-grok-build.md) uses a shell command. [Kimi Code CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-kimi-code.md) uses commands inside Kimi. Neither uses a connect name.
* [Qwen Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-qwen.md) and [legacy Gemini CLI](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-gemini-cli.md) offer extensions as an alternative to the MCP adapters below. For agy use [Antigravity](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-antigravity.md).

For an adapter, use the matching connect name.

| Agent | Name |
| - | - |
| Antigravity IDE / agy CLI | antigravity / antigravity-cli |
| Claude Code | claude-code |
| Cline | cline |
| Codex CLI | codex |
| Continue | continue |
| Cursor | cursor |
| Devin CLI | devin |
| Droid | droid |
| Gemini CLI | gemini-cli |
| GitHub Copilot CLI | copilot-cli |
| Hermes Agent | hermes |
| Kiro | kiro |
| Oh My Pi | omp |
| OpenClaw | openclaw |
| OpenCode | opencode |
| Pi | pi |
| Qwen Code | qwen |
| Warp | warp |
| Zed | zed |

If you cannot tell, ask the user. Do not guess.

## 3. Start the server

Check if a server is already running:

```bash theme={"dark"}
curl -fsS http://localhost:3111/agentmemory/livez
```

If this prints JSON with "status":"ok", go to step 4. If not, start the server as a background process so it keeps running after your command ends:

```bash theme={"dark"}
CI=1 nohup npx -y @agentmemory/agentmemory@latest > /tmp/agentmemory.log 2>&1 &
```

CI=1 turns off the interactive prompts. The first start downloads the runtime and can take several minutes. Wait for the server:

```bash theme={"dark"}
for i in $(seq 1 60); do curl -fsS http://localhost:3111/agentmemory/livez && break; sleep 5; done
```

Expect:

```json theme={"dark"}
{"service":"agentmemory","status":"ok","viewerPort":3113,"viewerSkipped":false}
```

If it does not answer after five minutes, read the last lines of /tmp/agentmemory.log and report only the relevant error with credentials and private data removed.
