---
title: "Quickstart"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/quickstart.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Quickstart."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-quickstart-2.md
---

# Quickstart

> Source: https://www.agent-memory.dev/docs/quickstart.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Quickstart.

> Connect a coding agent and verify that it can save and recall a decision.
Running Claude Code or Codex in Docker Sandboxes? Use the [sbx/agentmemory kit](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-sandboxes.md) instead of the npm setup below. The kit starts AgentMemory and connects your agent inside the sandbox.
You need Node.js 20 or newer and npm. These commands work on macOS, Linux, and native Windows (PowerShell). On Windows the first start installs the engine for you; see [Windows and WSL](by-subject/agentmemory-site/docs/agentmemory-site-docs-deployment.md) for known issues.
No model key is required for this walkthrough. Building your own integration? Use the [API quickstart](by-subject/agentmemory-site/docs/agentmemory-site-docs-guides-save-and-recall.md).
> [!TIP]
>
> Prefer to have your coding agent do the setup? Give it the prompt on [For AI agents](by-subject/agentmemory-site/docs/agentmemory-site-docs-for-agents.md). It installs AgentMemory, connects itself, and reports the result.
\*\*1. Start AgentMemory\*\*
```bash npx theme={"dark"}
npx -y @agentmemory/agentmemory@latest
```
```bash global install theme={"dark"}
npm install -g @agentmemory/agentmemory@latest
agentmemory
```
First startup downloads the runtime and its workers. Wait for the ready message. The REST API uses port 3111 and the viewer uses port 3113 by default.
In another terminal, check the running instance:
```bash theme={"dark"}
npx -y @agentmemory/agentmemory@latest status
```
Terminal output: agentmemory prints the REST API on port 3111, the viewer on 3113, and the engine on 49134; livez returns status ok; status reports Connected and healthy
A healthy start: the server banner, the public liveness probe, and status (v0.9.32)
If startup fails, follow [Troubleshooting](by-subject/agentmemory-site/docs/agentmemory-site-docs-troubleshooting.md) before connecting an agent.
\*\*2. Connect your agent\*\*
```bash theme={"dark"}
npx -y @agentmemory/agentmemory@latest connect
```

## Quickstart (continued 1)

Choose your agent from the interactive picker. connect  selects one directly. The CLI backs up existing configuration and installs the integration for that agent.
Follow the agent-specific guide for any additional capture setup:
\* [Claude Code](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-claude-code.md)
\* [Codex](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-codex.md)
\* [Cursor](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-cursor.md)
\* [Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-pi.md) and [Oh My Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-omp.md)
\* [All connectors](by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md)
Restart the agent so it loads the new tools or extension.
The checks below cover MCP clients and native Pi/OMP. For the native [OpenClaw](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-openclaw.md) or [Hermes](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-hermes.md) provider, use its integration guide's verification steps.
\*\*3. Save one decision\*\*
> [tab] MCP clients
>
> Ask the connected agent:
>
> ```text theme={"dark"}
> Use memory\_save to save this fact in project "payments-api":
> "The payments API requires an idempotency key for every charge request."
> Show me the saved memory ID.
> ```
> [tab] Pi and OMP
>
> These extensions select the current project automatically. Ask:
>
> ```text theme={"dark"}
> Use memory\_save to save this fact:
> "The payments API requires an idempotency key for every charge request."
> Show me the saved memory ID.
> ```
Confirm that the tool reports success and returns a memory ID. An answer from the agent without a successful tool call does not prove the decision was stored.
\*\*4. Recall it in a new session\*\*
Open a fresh agent session in the same project and ask:
> [tab] MCP clients
>
> ```text theme={"dark"}
> Use memory\_recall to search project "payments-api" for "idempotency key",
> with targetLayer "memory". Show the stored decision and its memory ID.
> ```
> [tab] Pi and OMP
>
> ```text theme={"dark"}
