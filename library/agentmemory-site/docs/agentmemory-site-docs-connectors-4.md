---
title: "Connectors: Available adapters (cont. 2)"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/connectors.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Connectors: Available adapters (cont. 2)."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors.md
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-connectors-3.md
---

# Connectors

> Source: https://www.agent-memory.dev/docs/connectors.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Connectors: Available adapters (cont. 2).

## Available adapters (cont. 2)

| [Oh My Pi](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-omp.md) | Native extension + skills; optional MCP | Installs in ~/.omp/agent/agentmemory and registers extensions in config.yml or config.yaml |
| [OpenHuman](by-subject/agentmemory-site/docs/agentmemory-site-docs-integrations-other-mcp-clients.md) | Native (manual) | Memory-trait host wired to the REST proxy at 3111; automation pending |
Hook-based agents capture observations automatically. MCP-only agents get a memory-usage guideline written into their rules file so the agent calls the tools on its own; the target per agent (global GEMINI.md, project .cursor/rules/\*.mdc, Kiro steering file, and so on) is documented on each integration page.

## Skills

After wiring, the summary suggests installing agentmemory's 18 skills into the same agents so they know when to call the tools:
```bash theme={"dark"}
npx skills add rohitg00/agentmemory -y
```
Native Pi, OMP, Hermes, and OpenClaw connectors already install the bundled skills. Other clients can use the command above. Skills requiring tools outside a native integration's small toolset need its optional MCP connection.

## Any other MCP client

The standalone stdio server works with anything that speaks MCP:
```bash theme={"dark"}
npx @agentmemory/mcp
```
