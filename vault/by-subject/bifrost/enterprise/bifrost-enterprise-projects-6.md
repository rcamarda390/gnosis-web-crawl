---
title: "Projects: Splitting caps between members (cont. 1)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Projects: Splitting caps between members (cont. 1)."
relates_to: ["bifrost-enterprise-projects", "bifrost-enterprise-projects-5", "bifrost-enterprise-projects-7"]
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Projects: Splitting caps between members (cont. 1).

## Splitting caps between members (cont. 1)

Per-member caps stated by hand are only available under `split_policy: none`. Under `equal` the split owns those rows, so the dashboard hides the editor and the API refuses the request. Switching a project to `equal` replaces any hand-written member caps with the equal division, and the dashboard asks before doing it.

## Calendar alignment

`calendar_aligned` moves a project's windows onto the calendar rather than running them from the moment each budget was created. It applies uniformly to the project's own money, every provider's and model's, and every member's derived share, so a member who joins mid-month still resets with everyone else.

Windows shorter than a day cannot be aligned and stay rolling even on an aligned project. The dashboard hides the toggle when no window on the project is a day or longer.

<Note>
  Turning alignment **on** re-anchors existing windows and keeps the spend already recorded against them. Turning it **off** returns those budgets to windows measured from their creation, which can land the next boundary in the past and clear the current window's spend on the next sweep. Prefer creating a project with the alignment you want.
</Note>

Quarterly budgets can name the first month of their fiscal year. Only that month's position within a quarter matters, so January, April, July and October all produce plain calendar quarters; the setting shifts anything only for the other eight starts. Rate limits carry no fiscal-quarter setting and always use calendar quarters.

***

## Configuration

<Tabs>
  <Tab title="Web UI">
    Navigate to **Governance** -> **Projects** in the Bifrost dashboard.

    The list shows every project you can see, with its providers, the budget closest to its cap, its access rule, its accounting mode, its member count, expiry and whether it is enabled. The **Budget** column shows the tightest cap across every tier, so a project whose per-model budget is nearly spent reads as nearly spent even when its overall budget is untouched.

    <Frame>
      <img src="https://mintcdn.com/bifrost/_vR9dXnL03_QyG4k/media/ui-projects-table.png?fit=max&auto=format&n=_vR9dXnL03_QyG4k&q=85&s=64e366fbf3faca51a2cc126f1a8fcffa" alt="Projects list page with provider chips, budget meters, access rule and member count columns" width="3492" height="2366" data-path="media/ui-projects-table.png" />
    </Frame>

    ### Creating a project

    Click **Create Project**.

    1. **Name and description.** The name is globally unique and is what `x-bf-project-name` refers to, so pick something callers can type.
    2. **Enabled.** On by default. A disabled project refuses every request that names it.
    3. **Expires.** Optional, with **7 days**, **30 days**, **90 days** and **1 year** presets or an explicit date. An expired project refuses every request that names it.
    4. **Access.** Who may use the project: `Explicit` to admit only a roster you manage, `Open` to admit every authenticated caller.

    <Frame>
      <img src="https://mintcdn.com/bifrost/_vR9dXnL03_QyG4k/media/ui-new-project.png?fit=max&auto=format&n=_vR9dXnL03_QyG4k&q=85&s=cda9e040abdc12f1f409ecece7cfdf16" alt="Create Project sheet showing name, description, enabled toggle, expiry presets and membership mode" width="3492" height="2366" data-path="media/ui-new-project.png" />
    </Frame>
