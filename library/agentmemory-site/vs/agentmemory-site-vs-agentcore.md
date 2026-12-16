---
title: "agentmemory vsAWS AgentCore Memory"
category: vs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/vs/agentcore
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use agentmemory vsAWS AgentCore Memory."
relates_to:
---

# agentmemory vsAWS AgentCore Memory

> Source: https://www.agent-memory.dev/vs/agentcore · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use agentmemory vsAWS AgentCore Memory.

A support ticket reopens after a billing fix. The developer needs the patch history and the support agent needs the customer’s last conversation.

We haven’t run AWS AgentCore Memory on our local test sets. [See measured comparisons](by-subject/agentmemory-site/general/agentmemory-site-vs.md)

## agentmemory vsAWS AgentCore Memory (continued 1)

| Topic | agentmemory | AWS AgentCore Memory |
| --- | --- | --- |
| When to choose | Find the commands and tests behind the fix when another coding agent takes over. | Recover a support session or recall customer preferences across sessions in an AWS application. |
| Deployment | [Local service or self-hosted with Docker and cloud templates Source for agentmemory Deployment](https://github.com/rohitg00/agentmemory/tree/main/deploy) | [Managed memory service in Amazon Bedrock AgentCore Source for AWS AgentCore Memory Deployment](https://aws.amazon.com/bedrock/agentcore/pricing/) |
| Capture | [Hooks on supported agents, explicit writes over MCP or HTTP Source for agentmemory Capture](by-subject/agentmemory-site/general/agentmemory-site-agents.md) | [Record session events and extract facts or preferences in the background Source for AWS AgentCore Memory Capture](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-types.html) |
| Retrieval | [BM25 without a model, graph matches and optional vectors Source for agentmemory Retrieval](https://github.com/rohitg00/agentmemory#search) | [List session events or search long-term records by meaning Source for AWS AgentCore Memory Retrieval](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-types.html) |
| Storage | [File-backed state by default, optional Redis Source for agentmemory Storage](https://github.com/rohitg00/agentmemory#readme) | [Raw session events and separate records for long-term knowledge Source for AWS AgentCore Memory Storage](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-types.html) |
| Integrations | [Agent plugins, MCP and JSON over HTTP from Python, Go, Rust or TypeScript Source for agentmemory Integrations](https://github.com/rohitg00/agentmemory#programmatic-access) | [AgentCore CLI for setup and Python SDK for writing events Source for AWS AgentCore Memory Integrations](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-get-started.html) |

## agentmemory vsAWS AgentCore Memory (continued 2)

| Topic | agentmemory | AWS AgentCore Memory |
| --- | --- | --- |
| License | [Apache 2.0. You cover hosting and any model usage. Source for agentmemory License](https://github.com/rohitg00/agentmemory/blob/main/LICENSE) | [AWS charges by usage for events and long-term records. Source for AWS AgentCore Memory License](https://aws.amazon.com/bedrock/agentcore/pricing/) |
| Get started | [Install agentmemory →](by-subject/agentmemory-site/general/agentmemory-site-index.md) | [AWS AgentCore Memory docs ↗](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-get-started.html) |

agentmemory and AWS AgentCore Memory compared
