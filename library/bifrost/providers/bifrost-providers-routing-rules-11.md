---
title: "Routing Rules: Debugging with Logs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/routing-rules.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Routing Rules: Debugging with Logs."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-routing-rules.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-10.md
  - by-subject/bifrost/providers/bifrost-providers-routing-rules-12.md
---

# Routing Rules

> Source: https://docs.getbifrost.ai/providers/routing-rules.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Routing Rules: Debugging with Logs.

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

## Rule From config.json Skipped at Startup

Symptom: A rule from config.json is not applied, and the startup log has a warning like priority 7 in scope global is already held by stored rule "route-old" ("Primary"), which is not in config.json. Releases before optional rule IDs exited instead, with routing rule with priority 7 already exists for scope 'global'.

Cause: The rule's id (or, for a rule without an id, its name or scope) changed in config.json, so it was treated as a new rule. With the default source_of_truth (split), the stored rule under the old identity is not deleted and still holds the priority.

Solution: Delete the stored rule named in the warning (in the UI or with DELETE /api/routing/rules/{rule_id}), or restore the rule's old id or name in config.json, then restart. Omitting id and keeping name stable avoids the problem for rules whose ID you do not need to control.

## Routing Stops Working After a Downgrade

> [!NOTE]
>
> This only affects a downgrade across the release that added key-pinned fallbacks, and only when a rule has a key_id (or, in config.json, a provider_key_name) on a fallback.
>
> * OSS: rolling back from 2.2.3 or later to 2.2.2 or earlier
> * Enterprise: rolling back from v2.2.3 or later to v2.2.2 or earlier
>
> Staying on either side of that line, or downgrading with no pinned fallback in any rule, is unaffected.

Symptom: After the rollback, the log shows failed to load plugin routing at startup, the routing plugin reports an error status, and GET /api/routing/rules returns 500. If the pinned fallback is in config.json rather than the database, Bifrost exits at startup with failed to unmarshal config instead.

Cause: Since 2.2.3, a fallback with a pinned key is a JSON object, both in config.json and in the fallbacks column of the routing_rules table. Earlier versions only decode string entries. In the database, the decode fails for the whole row, and because rules load in one query, that single row takes every routing rule down with it, including rules that never had a pinned fallback. In config.json, the decode fails for the whole file.

Solution: Rewrite each object entry back to its "provider/model" string, then restart Bifrost. The pinned key is dropped, so that fallback goes back to load-balanced key selection. Every other entry is left as it is.

If config.json defines routing rules, edit the file first: replace each fallback object under governance.routing_rules[].fallbacks with its "provider/model" string. Then run the statement for your config store backend once against the database; rows without an object entry are not touched.
