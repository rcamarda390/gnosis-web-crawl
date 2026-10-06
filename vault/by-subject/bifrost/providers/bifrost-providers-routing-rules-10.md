---
title: "Routing Rules: Best Practices (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing Rules: Best Practices (cont. 1)."
relates_to: ["bifrost-providers-routing-rules", "bifrost-providers-routing-rules-9", "bifrost-providers-routing-rules-11"]
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing Rules: Best Practices (cont. 1).

## Best Practices (cont. 1)

    * Log which rules match (logged in Bifrost logs as `[RoutingEngine]`)
    * Monitor routing decisions by scope
    * Alert on unexpected provider selection patterns
    * Review priority order occasionally

    ❌ **Don't forget:**

    * Disabling unused rules (instead of deleting)
    * Updating documentation when rules change
    * Testing failover chains
  </Accordion>
</AccordionGroup>

***

## Rule Not Matching

**Symptom**: Rule expression is correct but doesn't match

**Diagnosis**:

1. Check if rule is **enabled** (`enabled: true`)
2. Verify **scope matches** (check VirtualKey's team/customer hierarchy)
3. Check rule **priority** vs other rules in scope (lower priority evaluates first)
4. Verify **variable values**: Use `from_memory=true` to debug

**Solutions**:

```bash theme={null}
# Get current routing rules in memory
GET /api/routing/rules?from_memory=true

# Check if your variables are present
# Example: Is team_name actually set?
# Verify headers are lowercase in CEL
```

## Expression Compilation Error

**Symptom**: "Failed to compile rule: invalid CEL syntax"

**Common causes**:

* Unclosed quotes: `headers["x-tier` (missing closing quote)
* Invalid operators: `headers["x"] ??` (not standard CEL)
* String escaping: `headers["x-\type"]` (incorrect escape)

**Solutions**:

1. Use the visual CEL builder to avoid syntax errors
2. Test expressions incrementally
3. Check CEL operator documentation above
4. Wrap complex expressions in parentheses: `(A && B) || (C && D)`

## Wrong Provider Selected

**Symptom**: Request routed to unexpected provider

**Diagnosis**:

1. Multiple rules matching? (first-match-wins means earlier rules take precedence)
2. Governance routing already determined provider? (check scope hierarchy)
3. Load balancing changed key? (rule sets provider, LB sets key)

**Solutions**:

1. Lower priority of matching rules
2. Verify scope precedence (VirtualKey > Team > Customer > Global)
3. Check if another rule has lower priority and matches first
4. Review logs: `[RoutingEngine] Rule matched! Decision: provider=...`

## Header/Parameter Not Found

**Symptom**: "no such key" error in CEL evaluation

**This is normal!** Bifrost treats missing headers as non-matches:

```cel theme={null}
headers["x-optional"] == "value"  # Returns false if header missing
```

If you need to check if header exists:

```cel theme={null}
headers["x-optional"] != ""  # True only if present and non-empty
```

## Debugging with Logs

Enable debug logging to see routing rule evaluation:

```
[RoutingEngine] Starting rule evaluation for provider=openai, model=gpt-4o
[RoutingEngine] Scope chain: [virtual_key(vk-123) team(team-456) customer(cust-789) global]
[RoutingEngine] Evaluating scope=virtual_key, scopeID=vk-123, ruleCount=2
[RoutingEngine] Evaluating rule: id=rule-1, name=Premium Route, expression=headers["x-tier"]=="premium"
[RoutingEngine] Rule rule-1 evaluation result: matched=false
[RoutingEngine] Evaluating rule: id=rule-2, name=Budget Fallback, expression=budget_used>80
[RoutingEngine] Rule rule-2 evaluation result: matched=true
[RoutingEngine] Rule matched! Selected target: provider=groq, model=gpt-3.5-turbo (weight=1), fallbacks=[azure/gpt-4o]
```
