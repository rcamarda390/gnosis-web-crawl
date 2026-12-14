---
title: "Routing Rules: Best Practices"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: Best Practices."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-9.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-11.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: Best Practices.

## Best Practices

> [accordion] Rule Naming
>
> ✅ Good names:
>
> * "Premium Tier Fast Track"
> * "Budget Exhaustion Fallback"
> * "ML Team Anthropic Route"
> * "Production High Priority Route"
>
> ❌ Bad names:
>
> * "Rule 1"
> * "Fix"
> * "Temp"
> * "TODO"

> [accordion] CEL Expression Safety
>
> ✅ Safe patterns:
>
> ```cel theme={null}
> headers["x-tier"] == "premium"                    // Exact match
> headers["x-region"] in ["us", "eu", "asia"]      // Membership
> team_name.startsWith("prod-")                    // Prefix check
> budget_used > 80                                 // Numeric comparison
> ```
>
> ❌ Risky patterns:
>
> ```cel theme={null}
> headers["x-tier"].matches(".*premium.*")         // Complex regex
> headers["x-config"].contains("json")             // Fragile
> model.length() > 5 && ...                        // Undocumented behavior
> ```

> [accordion] Scope Management
>
> ✅ Good scope design:
>
> * Global rules for organization-wide policies
> * Customer scope for compliance (EU, data residency)
> * Team scope for team preferences
> * Virtual Key scope for specific integrations
>
> ❌ Avoid:
>
> * Too many virtual key-level rules (maintenance nightmare)
> * Conflicting rules across scopes
> * Rules that duplicate governance routing

> [accordion] Testing & Validation
>
> ✅ Validate before deployment:
>
> 1. Test CEL expression with expected headers
> 2. Verify provider/model exist in your setup
> 3. Check fallbacks are valid providers
> 4. Confirm scope\_id matches actual entity
> 5. Test with from_memory=true to verify in-memory state
>
> ❌ Don't:
>
> * Deploy rules without testing
> * Use nonexistent providers
> * Create circular fallback chains

## Best Practices (cont. 1)

> [accordion] Monitoring
>
> ✅ Track rule usage:
>
> * Log which rules match (logged in Bifrost logs as [RoutingEngine])
> * Monitor routing decisions by scope
> * Alert on unexpected provider selection patterns
> * Review priority order occasionally
>
> ❌ Don't forget:
>
> * Disabling unused rules (instead of deleting)
> * Updating documentation when rules change
> * Testing failover chains

## Rule Not Matching

Symptom: Rule expression is correct but doesn't match

Diagnosis:

1. Check if rule is enabled (enabled: true)
2. Verify scope matches (check VirtualKey's team/customer hierarchy)
3. Check rule priority vs other rules in scope (lower priority evaluates first)
4. Verify variable values: Use from_memory=true to debug

Solutions:

```bash theme={null}
# Get current routing rules in memory
GET /api/routing/rules?from_memory=true

# Check if your variables are present
# Example: Is team_name actually set?
# Verify headers are lowercase in CEL
```

## Expression Compilation Error

Symptom: "Failed to compile rule: invalid CEL syntax"

Common causes:

* Unclosed quotes: headers["x-tier (missing closing quote)
* Invalid operators: headers["x"] ?? (not standard CEL)
* String escaping: headers["x-\type"] (incorrect escape)

Solutions:

1. Use the visual CEL builder to avoid syntax errors
2. Test expressions incrementally
3. Check CEL operator documentation above
4. Wrap complex expressions in parentheses: (A && B) || (C && D)

## Wrong Provider Selected

Symptom: Request routed to unexpected provider

Diagnosis:

1. Multiple rules matching? (first-match-wins means earlier rules take precedence)
2. Governance routing already determined provider? (check scope hierarchy)
3. Load balancing changed key? (rule sets provider, LB sets key)

Solutions:

1. Lower priority of matching rules
2. Verify scope precedence (VirtualKey > Team > Customer > Global)
3. Check if another rule has lower priority and matches first
4. Review logs: [RoutingEngine] Rule matched! Decision: provider=...

## Header/Parameter Not Found

Symptom: "no such key" error in CEL evaluation

This is normal! Bifrost treats missing headers as non-matches:

```cel theme={null}
headers["x-optional"] == "value"  # Returns false if header missing
```

If you need to check if header exists:

```cel theme={null}
headers["x-optional"] != ""  # True only if present and non-empty
```
