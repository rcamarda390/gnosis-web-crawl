---
title: "Access Profiles: Automatic virtual key rotation"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Access Profiles: Automatic virtual key rotation."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-5.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-access-profiles-7.md
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Profiles: Automatic virtual key rotation.

## Automatic virtual key rotation

A profile can rotate the virtual keys owned by the users who hold it on a schedule, so credentials expire without anyone remembering to call the rotate endpoint. Set an interval (for example 30d) and, optionally, a first rotation time; after each run the next one is scheduled at run time + interval.

When a run comes due, Bifrost enqueues a background job that rotates, in batches of 25, every key owned by a user who holds this profile. Keys owned by teams, business units, and customers are not rotated automatically, even when the entity holds this profile. Each key gets a brand-new value exactly as if you had rotated it by hand:

* If client.vk_rotation_cooldown is set (Config → Security), the previous value keeps authenticating until the cooldown expires, so callers have time to pick up the new key.
* Leaving it unset, empty, or 0 disables the grace period, so the previous value stops working immediately.

Two dashboard notifications track each run: one when the job starts (profile name, how many keys will rotate, and until when the old values stay valid) and one when it finishes (how many keys rotated, failed, or were skipped).

Safety rules worth knowing:

## Automatic virtual key rotation (cont. 1)

* A key is never rotated twice for one scheduled run. Rotating again would push the previous value out and end the cooldown early. Retries, resumed jobs, catch-up runs after downtime, and keys rotated manually after the schedule fired are all skipped for that run.
* Manual rotation still works. The manual endpoints stay available on these keys; a key rotated manually inside the window is simply skipped by the scheduled run.
* Cluster-safe. Every node checks the schedule, but only one job is created per profile and due time, and rotated keys are gossiped to all nodes.
* Missed runs collapse into one. If the gateway was down past a due time, the next start performs a single catch-up rotation rather than one per missed period.
* Deactivated profiles pause. A deactivated profile is never rotated; reactivating it re-anchors an overdue schedule to now + interval so it does not fire immediately.

## Browse and create profiles

1. Navigate to Governance → Access Profiles.

Access Profiles list page with table columns and create button

The table shows Name, Description, Providers, Budgets, Rate Limit and per-row actions. Use Search or the active/inactive filter to narrow the list.

2. Click Create Profile.

## Fill in the basics

Create access profile form

* Name - Required and unique. Max 255 characters.
* Description - Optional, shown in the list view.

## Configure provider access

In the Allowed Providers section, add providers. For each provider:

Provider configuration in an access profile

* Allowed Models - Toggle All Models, or pick specific models. An empty selection allows no models from that provider.
* Provider Budget - One or more budget lines, each with a max limit and a reset duration (1h, 1d, 1w, 1M, 1Q, 1Y). Stack lines with different durations, for example a hard hourly cap plus a softer monthly cap. A quarterly line can follow your fiscal quarters - see [Quarterly budgets](https://docs.getbifrost.ai/features/governance/budget-and-limits.md#quarterly-budgets-and-fiscal-quarters).
* Maximum Tokens / Maximum Requests - Per-provider rate limits.
* Per-model budgets - Optionally cap individual models under this provider. Each holder of the profile gets its own copy: one per user, or one shared copy per team, business unit, or customer.

## Configure global budgets and rate limits

Global Budget Configuration lines apply across all providers. Global rate limits for tokens and requests follow the same number-plus-duration pattern.

## Align to the calendar

Turn on Align to calendar cycle to reset budgets and rate limits at the start of each calendar period (midnight UTC, start of the week, first of the month) instead of rolling from when they were created. Applies to durations of one day or longer.
