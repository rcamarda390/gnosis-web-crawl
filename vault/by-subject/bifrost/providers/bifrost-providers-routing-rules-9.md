---
title: "Routing Rules: Fallback Chain"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Routing Rules: Fallback Chain."
relates_to: ["bifrost-providers-routing-rules", "bifrost-providers-routing-rules-8", "bifrost-providers-routing-rules-10"]
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Routing Rules: Fallback Chain.

## Fallback Chain

Routing rules can define fallbacks that flow into load balancing:

```json theme={null}
{
  "provider": "openai",
  "fallbacks": ["azure/gpt-4o", "groq/gpt-3.5-turbo"]
}
```

If OpenAI fails:

1. Level 2 load balancing evaluates Azure keys
2. If all Azure keys fail, tries Groq

A fallback can pin its own provider key, which skips load balancing for that attempt:

```json theme={null}
{
  "provider": "openai",
  "fallbacks": [
    "azure/gpt-4o",
    { "provider": "vertex", "model": "gemini-2.5-pro", "key_id": "8f3c1d2e-..." }
  ]
}
```

Each attempt is pinned independently, so an unpinned fallback later in the chain still load balances normally. If the pinned key is not in that provider's pool, the attempt is skipped and the chain moves to the next entry.

A pin stays with its provider when [session affinity](/providers/session-affinity) reorders the chain. A session that moves the primary to another provider carries the target's pin onto that provider's fallback entry, and a fallback the session promotes brings its own pin to the primary attempt.

***

## Execution & Performance

### CEL Compilation

* **First evaluation**: CEL expression is compiled into a bytecode program
* **Subsequent evaluations**: Program is cached and reused
* **Performance**: Cached program evaluation is very fast (microseconds)
* **Memory**: Compiled programs cached in memory until Bifrost restart

### Priority & Ordering

Rules within the same scope are evaluated in **ascending priority order**:

```
Priority 0 → Priority 5 → Priority 10 → Priority 100 (first match wins)
```

**Best Practice:** Use priority 0-10 for critical rules, 100+ for fallbacks.

### Optimization Tips

1. **Order rules by likelihood**: Put frequently matching rules first
2. **Use specific scopes**: Avoid global scope when possible (narrower = faster)
3. **Avoid expensive string operations**: Prefer `==` over `.matches()` with regex
4. **Keep expressions simple**: Complex conditions increase evaluation time
5. **Use reasonable priorities**: Gaps in priorities (0, 10, 20) make reordering easy

***

## Best Practices

<AccordionGroup>
  <Accordion title="Rule Naming">
    ✅ **Good names:**

    * "Premium Tier Fast Track"
    * "Budget Exhaustion Fallback"
    * "ML Team Anthropic Route"
    * "Production High Priority Route"

    ❌ **Bad names:**

    * "Rule 1"
    * "Fix"
    * "Temp"
    * "TODO"
  </Accordion>

  <Accordion title="CEL Expression Safety">
    ✅ **Safe patterns:**

    ```cel theme={null}
    headers["x-tier"] == "premium"                    // Exact match
    headers["x-region"] in ["us", "eu", "asia"]      // Membership
    team_name.startsWith("prod-")                    // Prefix check
    budget_used > 80                                 // Numeric comparison
    ```

    ❌ **Risky patterns:**

    ```cel theme={null}
    headers["x-tier"].matches(".*premium.*")         // Complex regex
    headers["x-config"].contains("json")             // Fragile
    model.length() > 5 && ...                        // Undocumented behavior
    ```
  </Accordion>

  <Accordion title="Scope Management">
    ✅ **Good scope design:**

    * Global rules for organization-wide policies
    * Customer scope for compliance (EU, data residency)
    * Team scope for team preferences
    * Virtual Key scope for specific integrations

    ❌ **Avoid:**

    * Too many virtual key-level rules (maintenance nightmare)
    * Conflicting rules across scopes
    * Rules that duplicate governance routing
  </Accordion>

  <Accordion title="Testing & Validation">
    ✅ **Validate before deployment:**

    1. Test CEL expression with expected headers
    2. Verify provider/model exist in your setup
    3. Check fallbacks are valid providers
    4. Confirm scope\_id matches actual entity
    5. Test with `from_memory=true` to verify in-memory state

    ❌ **Don't:**

    * Deploy rules without testing
    * Use nonexistent providers
    * Create circular fallback chains
  </Accordion>

  <Accordion title="Monitoring">
    ✅ **Track rule usage:**
