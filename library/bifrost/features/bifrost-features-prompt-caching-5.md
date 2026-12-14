---
title: "Auto Prompt Caching: Injection points (cont. 1)"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/prompt-caching.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Auto Prompt Caching: Injection points (cont. 1)."
relates_to:
  - by-subject/bifrost/features/bifrost-features-prompt-caching.md
  - by-subject/bifrost/features/bifrost-features-prompt-caching-4.md
  - by-subject/bifrost/features/bifrost-features-prompt-caching-6.md
---

# Auto Prompt Caching

> Source: https://docs.getbifrost.ai/features/prompt-caching.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Auto Prompt Caching: Injection points (cont. 1).

## Injection points (cont. 1)

* Role and index combine with AND. A point with both matches only when the message at that index has that role.
* Role alone matches every message with that role. Four user messages produce four markers, which is the whole budget.
* Tool results count as user turns. A Responses function_call_output item and a Chat tool message are the client-supplied turn after a tool call, so role: "user" reaches them and an index that lands on one marks it. The marker goes on the tool result itself, which an agent loop makes the last message on every tool-calling turn.
* Index alone matches one message. An index past either end of the conversation matches nothing. A conversation shorter than the configured index is normal in the early turns of a session, so it is not treated as an error and no other message is marked in its place.
* A point with neither role nor index matches nothing. It is almost certainly a mistake, and marking every message would burn the whole budget.
* The last cacheable block of each match is marked, not the first. A point names a message you want cached through to its end, unlike the default strategy which names a prefix boundary.
* At most four markers are emitted, in the order the points are listed. Points beyond the budget are ignored.
* Any point replaces the default strategy. auto_inject is still required to turn the feature on, but once at least one point is present the first-block rule no longer applies.

Example: cache the system prompt and the latest user turn

```json theme={null}
{
  "prompt_cache": {
    "auto_inject": true,
    "cache_control_injection_points": [
      { "location": "message", "role": "system" },
      { "location": "message", "role": "user", "index": -1 }
    ]
  }
}
```

This is the shape most chat applications want: the system prompt is a stable prefix, and
marking the newest user message caches everything up to it for the next turn.

Example: pin the first two messages

## Injection points (cont. 2)

```json theme={null}
{
  "prompt_cache": {
    "auto_inject": true,
    "cache_control_injection_points": [
      { "location": "message", "index": 0 },
      { "location": "message", "index": 1 }
    ]
  }
}
```

> [!WARNING]
>
> Every point that matches spends one of the four markers. A role: "assistant" point on a
> long conversation fills the budget with the first four assistant messages and leaves
> nothing for the messages you actually care about. Prefer negative indexes for
> "the latest" and role-plus-index for a specific slot.
