---
title: "Access Profiles: Automatic virtual key rotation"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/access-profiles.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Access Profiles: Automatic virtual key rotation."
relates_to: ["bifrost-enterprise-access-profiles", "bifrost-enterprise-access-profiles-2", "bifrost-enterprise-access-profiles-4"]
---

# Access Profiles

> Source: https://docs.getbifrost.ai/enterprise/access-profiles.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Access Profiles: Automatic virtual key rotation.

## Automatic virtual key rotation

A profile can rotate the virtual keys it manages on a schedule, so credentials expire without anyone remembering to call the rotate endpoint. Set an **interval** (for example `30d`) and, optionally, a **first rotation** time; after each run the next one is scheduled at run time + interval.

When a run comes due, Bifrost enqueues a background job that rotates every managed key in batches of 25. A key counts as managed when it is assigned to a user who holds this profile, which is the same rule that locks managed keys from direct edits. Each key gets a brand-new value exactly as if you had rotated it by hand:

* If `client.vk_rotation_cooldown` is set (Config → Security), the previous value keeps authenticating until the cooldown expires, so callers have time to pick up the new key.
* Leaving it unset, empty, or `0` disables the grace period, so the previous value stops working immediately.

Two dashboard notifications track each run: one when the job starts (profile name, how many keys will rotate, and until when the old values stay valid) and one when it finishes (how many keys rotated, failed, or were skipped).

Safety rules worth knowing:

## Automatic virtual key rotation (cont. 1)

* **A key is never rotated twice for one scheduled run.** Rotating again would push the previous value out and end the cooldown early. Retries, resumed jobs, catch-up runs after downtime, and keys rotated manually after the schedule fired are all skipped for that run.
* **Manual rotation still works.** The manual endpoints stay available on managed keys; a key rotated manually inside the window is simply skipped by the scheduled run.
* **Cluster-safe.** Every node checks the schedule, but only one job is created per profile and due time, and rotated keys are gossiped to all nodes.
* **Missed runs collapse into one.** If the gateway was down past a due time, the next start performs a single catch-up rotation rather than one per missed period.
* **Deactivated profiles pause.** A deactivated profile is never rotated; reactivating it re-anchors an overdue schedule to now + interval so it does not fire immediately.

***

## Browse and create profiles

1. Navigate to **Workspace** -> **Governance & Access Control** -> **Access Profiles**.

<Frame>
  <img src="https://mintcdn.com/bifrost/QLFHHuNxpXu9WNnT/media/access-profiles/access-profiles-home.png?fit=max&auto=format&n=QLFHHuNxpXu9WNnT&q=85&s=de95c87b308d566a0918c3f5d3eecf4d" alt="Access Profiles list page with table columns and create button" width="3584" height="2450" data-path="media/access-profiles/access-profiles-home.png" />
</Frame>

The table shows **Name**, **Description**, **Providers**, **Budgets**, **Rate Limit** and per-row actions.

2. Use **Search** or the active/inactive filter to narrow the list. Page size is 25.
3. Click **Create Profile**. The create sheet opens.

## Fill in the basics

<Frame>
  <img src="https://mintcdn.com/bifrost/QLFHHuNxpXu9WNnT/media/access-profiles/new-access-profile.png?fit=max&auto=format&n=QLFHHuNxpXu9WNnT&q=85&s=00db35c1d14923fea3166f172950fe56" alt="Access Profiles list page with table columns and create button" width="3584" height="2450" data-path="media/access-profiles/new-access-profile.png" />
</Frame>

* **Name** - Required, unique, trimmed. Max 255 characters.
* **Description** - Optional, shown in the list view.
