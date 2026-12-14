---
title: "Routers: Example: a three-tier ladder"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/routers.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routers: Example: a three-tier ladder."
relates_to:
  - by-subject/bifrost/features/bifrost-features-routers.md
  - by-subject/bifrost/features/bifrost-features-routers-23.md
  - by-subject/bifrost/features/bifrost-features-routers-25.md
---

# Routers

> Source: https://docs.getbifrost.ai/features/routers.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routers: Example: a three-tier ladder.

## Example: a three-tier ladder

Before, three routing rules read complexity_tier:

```json theme={null}
{
  "governance": {
    "complexity_analyzer_config": {
      "classifier": "decision",
      "decision": { "provider": "typesafe", "model": "jev-latest" },
      "session": { "enabled": true },
      "keywords": {
        "simple_keywords": ["fix the grammar in this sentence."],
        "medium_keywords": ["apply a standard method to this technical question."],
        "complex_keywords": ["design a solution under several competing constraints."]
      }
    },
    "routing_rules": [
      {
        "id": "complexity-simple",
        "name": "Simple → Fast model",
        "enabled": true,
        "cel_expression": "complexity_tier == \"SIMPLE\"",
        "targets": [{ "provider": "groq", "model": "llama-3.1-8b-instant", "weight": 1 }],
        "scope": "global",
        "priority": 0
      },
      {
        "id": "complexity-medium",
        "name": "Medium → Balanced model",
        "enabled": true,
        "cel_expression": "complexity_tier == \"MEDIUM\"",
        "targets": [{ "provider": "openai", "model": "gpt-4o-mini", "weight": 1 }],
        "scope": "global",
        "priority": 1
      },
      {
        "id": "complexity-complex",
        "name": "Complex → Frontier model",
        "enabled": true,
        "cel_expression": "complexity_tier == \"COMPLEX\"",
        "targets": [{ "provider": "anthropic", "model": "claude-opus-4-5", "weight": 1 }],
        "scope": "global",
        "priority": 2
      }
    ]
  }
}
```

After, one router does the same, and the three rules and complexity_analyzer_config are removed from the file:

## Example: a three-tier ladder (cont. 1)

```json theme={null}
{
  "model_routers": [
    {
      "id": "general",
      "name": "General",
      "classifier": "decision",
      "decision": { "provider": "typesafe", "model": "jev-latest" },
      "session": { "enabled": true },
      "keywords": {
        "simple_keywords": ["fix the grammar in this sentence."],
        "medium_keywords": ["apply a standard method to this technical question."],
        "complex_keywords": ["design a solution under several competing constraints."]
      },
      "targets": [
        { "tier": "SIMPLE", "provider": "groq", "model": "llama-3.1-8b-instant", "weight": 1 },
        { "tier": "MEDIUM", "provider": "openai", "model": "gpt-4o-mini", "weight": 1 },
        { "tier": "COMPLEX", "provider": "anthropic", "model": "claude-opus-4-5", "weight": 1 }
      ],
      "routing": { "enabled": true, "scope": "global", "priority": 0 }
    }
  ]
}
```

> [!WARNING]
>
> Removing the rules from config.json does not delete them from the store. In the default split mode, stored rules the file no longer lists are kept, and with "source_of_truth": "config.json" a section the file leaves out is left alone too. Turn the three rules off or delete them in Models > Routing Rules (or with DELETE /api/routing/rules/{rule_id}) when you turn the router on, as in Switch over.

A team-scoped rule such as complexity_tier == "COMPLEX" with "scope": "team" becomes a router with that team's scope, the Complex target, and no Simple or Medium target, so the team's other requests keep their model.
