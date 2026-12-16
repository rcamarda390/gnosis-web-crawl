---
title: "Privacy: What can leave your machine"
category: general
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/privacy
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Privacy: What can leave your machine."
relates_to:
  - by-subject/agentmemory-site/general/agentmemory-site-privacy.md
---

# Privacy

> Source: https://www.agent-memory.dev/privacy · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Privacy: What can leave your machine.

## [What can leave your machine](https://www.agent-memory.dev/privacy\#what-can-leave-your-machine)

By default, nothing that agentmemory records leaves your machine. Search runs on local keyword matching and no AI model is called. Content is sent elsewhere only after you turn on one of these options:

- An LLM provider. When AGENTMEMORY_LLM_PROVIDER selects Anthropic, OpenAI, Gemini, OpenRouter or MiniMax, session summaries, consolidation and reflection send excerpts of recorded prompts, tool calls and replies to that provider. With AGENTMEMORY_AUTO_COMPRESS=true, each new observation is also sent for compression. A provider key that is already in your environment for another tool is never enough to turn this on. An OpenAI-compatible server on your own machine, such as Ollama, keeps the content local.
- The Claude Agent SDK fallback. With AGENTMEMORY_ALLOW_AGENT_SDK=true and no provider selected, the same excerpts go to Claude through the Claude Agent SDK.
- A cloud embedding provider. When EMBEDDING_PROVIDER is gemini,openai, voyage, cohere or openrouter, the text of observations, memories and search queries is sent to that service to build search vectors.EMBEDDING_PROVIDER=local runs on your machine.
- A remote state backend. A Redis backend stores all records on the Redis server you configure.
- Mesh sync. It sends memories to peer agentmemory servers that you register.
- A remote agentmemory server. If you point a plugin at a server on another machine, the hooks send what they record to that server. The plugins send the server secret only over HTTPS or to a loopback address.
- A remote workspace. The workspace server receives the messages you save and the queries you send. If you specify a team, members with read access can retrieve those records. Omit the team to keep records private to your workspace identity.

Each of these services handles the content it receives under its own privacy policy. Installation, updates and the first local embedding model download also need network access, and send no recorded content.

## [View, export and delete](https://www.agent-memory.dev/privacy\#view-export-and-delete)

- View records in the viewer at http://localhost:3113, or run agentmemory status.
- Export personal records with the memory_export tool or GET /agentmemory/export.
- Delete individual personal records with the forget skill or the memory_governance_delete tool.
- Use workspace_export to download workspace records for a project. Correcting a record leaves the earlier version available by ID. Use workspace_forget for each version you want to remove. Manage backups separately.
- To remove local data, stop the server with agentmemory stop and delete the data folder, the capture spool inside it, and ~/.agentmemory. With a Redis state backend, also delete agentmemory's records from that Redis server, for example by flushing the Redis database you gave agentmemory.

## [Telemetry](https://www.agent-memory.dev/privacy\#telemetry)

None. agentmemory sends no usage data, and it starts the iii engine with its usage telemetry turned off.

## [Children](https://www.agent-memory.dev/privacy\#children)

agentmemory is a developer tool and is not intended for people under 18.

## [Contact](https://www.agent-memory.dev/privacy\#contact)

[github.com/rohitg00/agentmemory/issues](https://github.com/rohitg00/agentmemory/issues)
