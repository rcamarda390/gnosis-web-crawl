---
title: "codeburn-repo README: The problem"
category: general
audience: agent
tags: ["codeburn-repo"]
source_url: https://github.com/getagentseal/codeburn/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "codeburn@29c1de8 (2026-11-23)"
task: "Use codeburn-repo README: The problem."
relates_to:
  - by-subject/codeburn-repo/general/codeburn-repo-readme.md
  - by-subject/codeburn-repo/general/codeburn-repo-readme-3.md
---

# codeburn-repo README

> Source: https://github.com/getagentseal/codeburn/blob/HEAD/README.md · Verified against: codeburn@29c1de8 (2026-11-23) · Last reviewed: 2026-11-25 · Task: Use codeburn-repo README: The problem.

## The problem

Your bill gives you a month total. It does not break that down by project, by model or by task, and it does not show which part of it was wasted.

Claude Code, Codex, Cursor and the rest each write a session file every time you use them, and those files hold every token and every model call. CodeBurn reads those files and produces the breakdown.

<p align="center">
  <img src="https://raw.githubusercontent.com/getagentseal/codeburn/main/assets/readme/all-surfaces.png" alt="CodeBurn on macOS: the desktop app Overview, the menu bar popover, the Capacity Dock rail on the screen edge, and the Claude glance card, all open at once" />
</p>

<p align="center"><sub>Desktop app, macOS menu bar, Capacity Dock and the Claude glance card, one engine behind all of them.</sub></p>

## Sixty seconds

```bash
npx codeburn
```

There is no account and no sign-up. CodeBurn looks in the folders your tools already write to, prices every token, and prints what you spent.

Under the total are the tables: cost by tool, by model, by project and by task. Task means what the agent was doing, such as coding, debugging or planning, worked out from the session itself.

Arrow keys move the period, from today out to your whole history. Press <kbd>p</kbd> to switch between tools. Press <kbd>q</kbd> to quit.

<p align="center">
  <img src="https://raw.githubusercontent.com/getagentseal/codeburn/main/assets/readme/terminal.png" alt="The codeburn terminal dashboard: today's cost, per-model and per-project tables, and a daily activity chart" />
</p>

## See it

The desktop app is the same data with room to move around in. It opens on today: what you have spent, what the month is on pace to cost, and the last thirty days day by day.

One click from the clock, the menu bar popover shows the short version of that page. The Capacity Dock adds a ring per provider at the screen edge. Hover a ring and a glance card tells you what is running right now and which limits are filling up.

All four read the same files on your disk, so they show the same numbers, allowing for when each one last refreshed.

The same numbers are in your browser with codeburn web, and in the terminal with codeburn.

## Understand it

Every number in the app is clickable. Click today's total and you land on Sessions, one row per session with its project, its model, its tokens and its cost. Click a row and you get the turns inside it, so you can see which part of the work was expensive.

On the Spend page the same money is cut four ways, by project, by git branch, by model and by task. The branch view adds up every session you ran while you were on that branch, so you get the cost of a feature.

Compare periods puts two date ranges side by side and shows the difference. Use it after you change something, a model or a workflow or a prompt, to find out whether the change actually cost less.

The Pull requests page matches spend against the pull requests your sessions recorded, so you can see which spend shipped ([Yield](by-subject/codeburn-repo/docs/codeburn-repo-docs-yield.md)).

## Fix it

```bash
codeburn optimize
```

Optimize reads your sessions and your config, then lists what costs tokens without earning them. A file the agent re-reads on every turn. An MCP server you installed months ago and never call. A CLAUDE.md that grew long enough to ride along in every single request.

Each finding comes with a grade, the fix, and what that fix should save you over the period it scanned.

<p align="center">
  <img src="https://raw.githubusercontent.com/getagentseal/codeburn/main/assets/readme/optimize.png" alt="CodeBurn Optimize: a setup health grade with findings, estimated savings, and the fix for each one" />
</p>

CodeBurn can make the config changes for you, and take them back:

```bash
codeburn optimize --apply   # review and apply
codeburn act undo --last    # put it back
```

Files are backed up before they are changed, and you see the change before anything is applied. A few days later, codeburn act report checks what each fix promised against what your sessions actually did, including the fixes that changed nothing.
