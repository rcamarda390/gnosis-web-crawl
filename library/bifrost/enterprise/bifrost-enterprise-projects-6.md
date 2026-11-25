---
title: "Projects: Splitting caps between members"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/projects.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Projects: Splitting caps between members."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-5.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-projects-7.md
---

# Projects

> Source: https://docs.getbifrost.ai/enterprise/projects.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Projects: Splitting caps between members.

## Splitting caps between members

split_policy decides whether the project's caps are shared as one pot or sliced per member.

* none (default) holds everyone together in the project's caps. Individual members can still be given their own caps by hand, from the Members tab.
* equal gives every member an equal slice of every budget and rate limit the project holds, at every tier, as a cap within it. The project's own money, each provider's, and each model's all divide by head count.

A member's slice is a second cap, not a replacement. The budget it slices still caps the whole, both are checked, and whichever binds first refuses. So six members sharing \$5,000 under an equal split are capped individually near \$833 and collectively at \$5,000.

Budgets divide exactly. Rate-limit token and request counts divide with whole numbers, so a small remainder can be left unallocated rather than handed to an arbitrary member. A rate limit too small to give every member a whole unit is refused rather than stored, so an equal split can never leave a member with a slice of zero: if a project's token limit will not divide by its roster, raise the limit or shrink the roster before the edit is accepted.

Adding or removing a member redivides every slice automatically. Under equal that work is queued and runs in the background, with progress reported in the dashboard; under none only the affected member's own caps change, and that happens immediately.

> [!NOTE]
>
> Redivision moves caps, never spend. Adding a seventh member to a \$5,000 project drops everyone's slice from about \$833 to about \$714, so a member who has already spent \$900 is refused until the window resets. Removing a member widens everyone else's slice the same way.

## Splitting caps between members (cont. 1)

Per-member caps stated by hand are only available under split_policy: none. Under equal the split owns those rows, so the dashboard hides the editor and the API refuses the request. Switching a project to equal replaces any hand-written member caps with the equal division, and the dashboard asks before doing it.

## Calendar alignment

calendar_aligned moves a project's windows onto the calendar rather than running them from the moment each budget was created. It applies uniformly to the project's own money, every provider's and model's, and every member's derived share, so a member who joins mid-month still resets with everyone else.

Windows shorter than a day cannot be aligned and stay rolling even on an aligned project. The dashboard hides the toggle when no window on the project is a day or longer.

> [!NOTE]
>
> Turning alignment on re-anchors existing windows and keeps the spend already recorded against them. Turning it off returns those budgets to windows measured from their creation, which can land the next boundary in the past and clear the current window's spend on the next sweep. Prefer creating a project with the alignment you want.

Quarterly budgets can name the first month of their fiscal year. Only that month's position within a quarter matters, so January, April, July and October all produce plain calendar quarters; the setting shifts anything only for the other eight starts. Rate limits carry no fiscal-quarter setting and always use calendar quarters.
