---
title: "Access Profiles: Auto-assign Engineering profile to the Engineer role"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Access Profiles: Auto-assign Engineering profile to the Engineer role."
relates_to: ["bifrost-enterprise-access-profiles", "bifrost-enterprise-access-profiles-6"]
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Access Profiles: Auto-assign Engineering profile to the Engineer role.

## Auto-assign Engineering profile to the Engineer role

1. Create the profile through the UI or API with the desired provider configs, budgets, and MCP access.
2. From the Engineer role, attach the profile. Toggle "Apply to existing users" to backfill current members.
3. Bifrost issues a virtual key for every member of the Engineer role and continues to auto-issue for any user who later gains the role.

## Force every key an Engineer creates onto the Engineering policy

Prerequisite: the Engineering profile is already assigned to the Engineer role (see the example above), so members have it to govern their keys.

1. Edit the Engineering profile and turn on **Govern virtual keys created by members**. Save.
2. From now on, whenever an Engineer (signed in via SSO) creates a virtual key, it is placed under the Engineering profile automatically - same providers, model whitelist, budgets, rate limits, and MCP access - attached to them and locked from direct edits.
3. To bring keys they created earlier under the policy too, open each key and assign it to the user; it is adopted into their profile on assignment.

## Rotate every Engineering key monthly

1. Under **Config → Security**, set **Cooldown After Virtual Key Rotation** to something like `1h` so callers have time to switch keys.
2. Edit the Engineering profile, set **Automatic key rotation** to **Every 30 days**, and optionally pick a **First rotation** such as the next maintenance window. Save.
3. When the run starts, a notification lists how many keys are rotating and until when the old values keep working; a second notification confirms how many rotated. The profile's **Next Rotation** moves 30 days past the run.

The same schedule can be declared in `config.json`:

```json theme={null}
{
	"access_profiles": [
		{
			"name": "Engineering",
			"auto_rotation_interval": "30d",
			"provider_configs": [{ "provider_name": "openai", "allow_all_models": true }]
		}
	]
}
```

## Raise the monthly budget without resetting accumulated usage

1. Edit the template and set the new monthly budget.
2. Open the propagate dialog. Check only **Budgets**.
3. Click **Propagate**. The new budget is pushed to every assigned user; each user's current month-to-date usage is preserved (default behavior).

## Tighten MCP access only

1. Edit the template and replace the Virtual MCP reference.
2. Open the propagate dialog. Check **Virtual MCPs**, **MCP Servers**, and **MCP Tool Overrides**. Leave budgets and rate limits unchecked.
3. Click **Propagate**. Budgets and rate limits are not touched; only MCP access changes flow through.

## Give one user an individual per-model budget

1. Navigate to **Budget & Limits → Model Limits** and click **Add Model Limit**.
2. Select a **Provider** and **Model Name**, set **Scope** to `User`, and pick the target user.
3. Add one or more budget lines and any rate limits. Click **Create Limit**.

Or via the API:

```bash theme={null}
curl -X POST "http://localhost:8080/api/governance/model-configs" \
  -H "Content-Type: application/json" \
  -d '{
    "model_name": "claude-opus-4-8",
    "provider": "anthropic",
    "scope": "user",
    "scope_id": "<user-id>",
    "budgets": [
      { "max_limit": 20.00, "reset_duration": "1M" }
    ]
  }'
```

***

## Next steps

* **[Projects](/enterprise/projects)** - Scope access and spend to a piece of work rather than to a person, chosen per request.
* **[Data Access Control](/enterprise/data-access-control)** - Scope which profiles each operator can see.
* **[RBAC](/enterprise/rbac)** - Define the roles that profiles auto-attach to.
* **[Virtual Keys](/features/governance/virtual-keys)** - Understand the underlying virtual key concept.
* **[Virtual MCPs](/enterprise/virtual-mcps)** - Bundle MCP tools for reuse inside profiles.
* **[Model Limits](/features/governance/model-limits#per-user-model-limits-enterprise)** - How a profile's per-model budgets surface as per-user limits.
* **[Audit Logs](/enterprise/audit-logs)** - Cross-reference profile changes with downstream impact.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
