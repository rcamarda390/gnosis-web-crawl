---
title: "codeburn-repo README: Questions (cont. 3)"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use codeburn-repo README: Questions (cont. 3)."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-readme.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-9.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-11.md
---

# codeburn-repo README

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/README.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use codeburn-repo README: Questions (cont. 3).

## Questions (cont. 3)

The app has a Pull requests page, and codeburn sessions --by-pr is the same report in the terminal. It groups spend by the PR links your sessions recorded, and expanding a row takes you to the sessions behind it. Turns that touched more than one PR contribute their share to each, so the rows are not an exclusive split, and spend tied to no PR is labeled rather than hidden. The links come from what the session wrote down, so CodeBurn never calls GitHub and never checks whether the PR merged. For that part, codeburn yield correlates sessions with commits and sorts the spend into productive, reverted and abandoned, and the Overview's Cost per outcome panel shows cost per commit and cost per productive session. See [Yield](by-subject/codeburn-repo/docs/codeburn-repo-docs-yield.md).

</details>

Subscriptions and limits

<details>
<summary><strong>I pay a flat fee for Claude Max. Why does CodeBurn show me dollars?</strong></summary>

The dollar figure is what your tokens would have cost at API rates. It is not an invoice. The card labels it API-equivalent, not a live provider window. It is still the only per-session, per-project, per-model number you can get on a subscription, because a subscription gives you one price and no breakdown. Run codeburn plan set claude-max and the Plans page then shows what you have spent this cycle as a share of the plan, and whether you are on track or on pace to exceed it. See [Plans and quota](by-subject/codeburn-repo/docs/codeburn-repo-docs-plans-and-quota.md).

</details>

<details>
<summary><strong>I keep hitting my 5-hour or weekly limit. Can I see it coming?</strong></summary>

## Questions (cont. 4)

codeburn quota asks each provider how much of your plan is left, signing the request with the credential that tool already stores on your machine. For Claude that is a 5-hour row and a weekly row, each with a percentage used and a reset time, shown as 42% used · resets in 3h 20m on the Plans page's Live quota panel. The Capacity Dock carries the same reading, and the macOS menu bar can carry a second line with quota remaining and its countdown. CodeBurn does not predict the hour you will run out. What you get is how full the window is and when it clears.

</details>

<details>
<summary><strong>Is my plan the right size, or am I paying for capacity I never use?</strong></summary>

Set what you pay for with codeburn plan set claude-max, or claude-pro, cursor-pro, copilot-pro, google-ai-pro, or custom --monthly-usd 200 --provider codex. The Plans page then shows spend this cycle against that budget with a pacing line, either On track or on pace to exceed with the projected figure and the date. After two or three cycles the pattern is clear. Consistently under a quarter of the plan means you are buying capacity you do not use, and consistently over means the cheaper plan is costing you. CodeBurn shows the share and the pace, and leaves the choice of plan to you.

</details>

<details>
<summary><strong>Three tools, three subscriptions. What is my real total?</strong></summary>

Plans are stored per provider, so codeburn plan set claude-max, codeburn plan set cursor-pro and a custom Codex plan sit side by side rather than blending into one figure. codeburn plan prints them all, and the app carries one card per active plan with its own spent, percentage and overage. The spend tables stay per tool underneath, so you can see which subscription is carrying the work and which one is idle. Copilot is tracked in AI credits rather than dollars, because credits are what Copilot actually meters.

</details>

How my agent works
