---
title: "Routing Rules"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing Rules."
relates_to: ["bifrost-providers-routing-rules-2"]
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing Rules.

> Configure dynamic, expression-based routing decisions using CEL expressions to control how requests are routed across providers.

## Overview

Routing Rules provide dynamic, expression-based control over request routing. They execute **before governance provider selection** and can override it, allowing you to make sophisticated routing decisions based on request context, headers, parameters, capacity metrics, and organizational hierarchy.

<Frame>
  <img src="https://mintcdn.com/bifrost/XWBHah5n2zyNpISn/media/ui-routing-tree.png?fit=max&auto=format&n=XWBHah5n2zyNpISn&q=85&s=137ce88407908433eb9de33600d24f02" alt="Routing Rules Tree" width="3492" height="2366" data-path="media/ui-routing-tree.png" />
</Frame>

Unlike governance routing (which uses static provider weights), routing rules use **CEL expressions** (Common Expression Language) to evaluate conditions at runtime and make routing decisions dynamically.

***

## How It Works

### Request Flow

<img src="https://mintcdn.com/bifrost/1dT1Z8aDrptJAYPC/media/routing-rules-flow.svg?fit=max&auto=format&n=1dT1Z8aDrptJAYPC&q=85&s=6b1c44d486154195d45df8576738f125" alt="Routing Rules Request Flow" width="1400" height="1320" data-path="media/routing-rules-flow.svg" />

### Scope Hierarchy & Precedence

Routing rules are organized by scope with **first-match-wins** evaluation:

```
VirtualKey Scope (Highest Priority)
    ↓
Team Scope
    ↓
Customer Scope
    ↓
Global Scope (Lowest Priority, applies to all)
```

**How it works:**

1. When a request arrives with a Virtual Key, Bifrost builds a scope chain
2. Rules are evaluated in scope order (highest to lowest)
3. The **first matching rule** wins - no further rules are evaluated in that iteration
4. Within each scope, rules are sorted by **priority** (ascending: 0 evaluates before 10)
5. If the matched rule has `chain_rule: true`, the resolved provider/model becomes the new context and the full scope chain is re-evaluated from the top
6. If no rule matches (or the matched rule is terminal), the current decision is applied
7. If no rule ever matches, the incoming provider/model is used unchanged

**Example:**

```
VirtualKey (vk-123) is attached to Team (team-456),
which belongs to Customer (cust-789)

Evaluation order:
1. Check Virtual Key scope rules (vk-123)
2. Check Team scope rules (team-456)
3. Check Customer scope rules (cust-789)
4. Check Global scope rules

First match → Decision
```
