---
title: "Multi Round-Trip Requests"
category: mcp
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/mcp/multi-round-trip-requests.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multi Round-Trip Requests."
relates_to:
  - by-subject/bifrost/mcp/bifrost-mcp-multi-round-trip-requests-2.md
---

# Multi Round-Trip Requests

> Source: https://docs.getbifrost.ai/mcp/multi-round-trip-requests.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multi Round-Trip Requests.

> Let MCP servers ask the user a question before a tool runs, and pass those questions through Bifrost's gateway to the MCP client.

## Overview

Some tools need one more answer before they run. A deploy tool may ask the user which environment to deploy to, and a tool that needs an account may ask the user to connect it first.

MCP 2026-07-28 standardizes this as Multi Round-Trip Requests. The server answers the tool call with the questions it needs answered instead of a result. The client asks the user, then calls the tool again with the answers, and the server completes the call.

Bifrost passes these questions through its [MCP gateway](by-subject/bifrost/mcp/bifrost-mcp-gateway-auth.md):

* Questions reach the user. The question goes to the MCP client connected to Bifrost, the user answers it there, and the answer goes back to the server on the retry.
* Servers only ask what the client can answer. Bifrost tells the server which kinds of questions the calling client supports.
* Any Bifrost node can take the retry. Bifrost keeps nothing between rounds, so in a cluster the retry can land on any node.
* Every round is logged. MCP Logs records each round, linked together, so you can follow the call from start to finish.

## How a question travels through Bifrost

```mermaid theme={null}
sequenceDiagram
    participant C as MCP client
    participant B as Bifrost
    participant S as MCP server
    C->>B: Call deploy
    B->>S: Call deploy, with what the client can answer
    S-->>B: Input required: "Which environment?"
    B-->>C: Input required: "Which environment?"
    Note over C: The user picks "staging"
    C->>B: Call deploy again, with the answer
    B->>S: Call deploy again, with the answer
    S-->>B: Result: "Deployed to staging"
    B-->>C: Result: "Deployed to staging"
```

Each round is an ordinary tool call, so it goes through authentication, governance and logging like any other, and counts as a tool call toward governance limits. Each round has its own tool execution timeout, so the time the user takes to answer doesn't count against it.

## What gets passed on

| What the server asks | Passed to the client | What the client must support |
| - | - | - |
| A question for the user, as a form | Yes | Form questions (elicitation) |
| A link for the user to open, such as connecting an account | Yes | Link questions (URL elicitation) |
| To retry the call later, with no question | Yes | Nothing |
| A completion from the client's model (sampling) | No | |
| The client's filesystem roots | No | |

Bifrost passes a round on only when the client can answer every question in it. Sampling is deprecated in MCP 2026-07-28, and Bifrost doesn't pass it on.
