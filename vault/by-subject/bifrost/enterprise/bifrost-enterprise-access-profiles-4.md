---
title: "Access Profiles: Configure provider access"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Access Profiles: Configure provider access."
relates_to: ["bifrost-enterprise-access-profiles", "bifrost-enterprise-access-profiles-3", "bifrost-enterprise-access-profiles-5"]
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Access Profiles: Configure provider access.

## Configure provider access

In the **Allowed Providers** accordion, add providers from the multi-select. For each provider:

<Frame>
  <img src="https://mintcdn.com/bifrost/QLFHHuNxpXu9WNnT/media/access-profiles/access-profile-provider-config.png?fit=max&auto=format&n=QLFHHuNxpXu9WNnT&q=85&s=8f67df904385aa957e5eb4f163b2de28" alt="Access Profiles list page with table columns and create button" width="1644" height="2306" data-path="media/access-profiles/access-profile-provider-config.png" />
</Frame>

* **Allowed Models** - Toggle **All Models** to allow every model, or pick specific models from the search-filtered list. An empty selection denies every model from that provider.
* **Provider Budget** - Add one or more budget lines. Each line has a **max limit** and a **reset duration** (`1h`, `1d`, `1w`, `1M`, `1Q`, `1Y`). You can stack multiple lines with different durations (for example, a hard hourly cap plus a softer monthly cap). A quarterly line can also carry a fiscal quarter start - see [Quarterly budgets](/features/governance/budget-and-limits#quarterly-budgets-and-fiscal-quarters).
* **Maximum Tokens** - Per-provider token rate limit.
* **Maximum Requests** - Per-provider request rate limit.
* **Per-model budgets** - Optionally cap individual models under this provider. These are separate from the provider budget above; each assigned user gets their own copy, counted separately. See [Give one user a per-model budget](#give-one-user-a-per-model-budget).

## Configure global budget and rate limits

Below the provider section, add **Global Budget Configuration** lines (these apply across all providers). Then set global rate limits for tokens and requests using the same number-plus-duration pattern.

## Toggle calendar alignment

Flip **Align to calendar cycle** to reset budgets and rate limits at the start of each calendar period (1st of the month, beginning of the week, midnight UTC for daily) instead of rolling from the creation time. This only applies to durations of one day or longer.

## Toggle member-key governance

Flip **Govern virtual keys created by members** so any virtual key a member of this profile creates is automatically placed under the profile - same providers, model whitelist, budgets, rate limits, and MCP access, attached to the creator, and locked from direct edits. Leave it off (default) to let members create standalone keys freely. See [Govern virtual keys created by members](#govern-virtual-keys-created-by-members) for the full behavior and its limits.

## Schedule automatic key rotation

Under **Automatic key rotation**, pick **Every 7 / 30 / 90 days** or **Custom** and enter a whole number of days or hours (`14d`, `12h`; minimum `1h`, maximum `365d`). Optionally set **First rotation** to control when the first run happens; leave it empty to start one interval from now. Choose **Off** to stop scheduling. The table and detail sheet show the schedule and the next run. See [Automatic virtual key rotation](#automatic-virtual-key-rotation) for what a run does and its safety rules.

<Frame>
  <img src="https://mintlify.s3.us-west-1.amazonaws.com/bifrost/media/enterprise/access-profiles/auto-rotation.png" alt="Automatic key rotation settings in the access profile form" />
</Frame>
