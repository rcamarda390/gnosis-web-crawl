---
title: "Interactions API"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Interactions API."
relates_to:
  - by-subject/bifrost/integrations/bifrost-integrations-genai-sdk-interactions-2.md
---

# Interactions API

> Source: https://docs.getbifrost.ai/integrations/genai-sdk/interactions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Interactions API.

> Call Google's Interactions API through Bifrost, on Gemini and Vertex or on any other provider, with stored turns, background runs and agents.

## Overview

Google's Interactions API keeps a conversation on Google's side. You send one turn, get back an interaction id, and name that id as previous_interaction_id on the next turn instead of resending the history. It also runs long jobs in the background and serves agents such as Deep Research.

Bifrost serves it as a typed route under /genai. Governance, logging, cost tracking and fallbacks apply to every call.

| Operation | Gemini path | Vertex path |
| - | - | - |
| Create | POST /genai/v1beta/interactions | POST /genai/v1beta1/projects/{project}/locations/{location}/interactions |
| Get (?stream=true replays it) | GET /genai/v1beta/interactions/{id} | GET .../interactions/{id} |
| Cancel a background run | POST /genai/v1beta/interactions/{id}/cancel | POST .../interactions/{id}/cancel |
| Delete | DELETE /genai/v1beta/interactions/{id} | DELETE .../interactions/{id} |

/genai/v1/interactions is accepted as well as /v1beta.

## Which provider runs the request

Bifrost picks the provider the same way it does for generateContent:

1. A provider/model prefix on model (or agent), such as openai/gpt-4o-mini.
2. The x-model-provider header.
3. Vertex when the path names a project and location, or the token is a Google OAuth token (Bearer ya29...).
4. Gemini otherwise.

For a get, cancel or delete, which carry no model, add ?provider=<name> when the run did not come from Gemini.

Gemini and Vertex. This includes a custom provider backed by either. Bifrost forwards your body to Google as you sent it and returns Google's response byte for byte, so every Interactions field works: agents, agent_config, environment, webhook_config, built-in tool steps and thought signatures. Bifrost only strips the provider prefix from model (or agent), removes its own fallbacks field, and sets stream: true on a streamed request that left it out. When a fallback switches between an agent and a model, the field is renamed to match, and agent_config cannot fall back to a model. An agent you host under your own name runs as an agent because your body names it in agent. Tools and steps with no Responses form, such as google_maps or a step type Bifrost does not model, still reach Google. Bifrost leaves them out only of the copy it uses for routing, governance and logging. A stream is Google's event stream, ending with event: done.
