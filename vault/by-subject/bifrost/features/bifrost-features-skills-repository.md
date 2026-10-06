---
title: "Skills Repository"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Skills Repository."
relates_to: ["bifrost-features-skills-repository-2"]
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Skills Repository.

> Create, version, and publish Agent Skills from Bifrost, then install them in Claude Code, Codex, and other skill-aware harnesses.

## Overview

The **Skills Repository** turns Bifrost into a central place to manage [Agent Skills](https://agentskills.io): reusable `SKILL.md` instructions plus any supporting files an agent needs.

Use it when you want to:

* create and maintain skills from the Bifrost dashboard
* attach reference files, examples, scripts, or assets to a skill
* publish immutable versions with SemVer
* register Bifrost as a skills marketplace for Claude Code and Codex
* install either one skill at a time or the bundled `bifrost-all-skills` plugin

<Note>
  Management actions are authenticated and permission-gated. Marketplace and download URLs are public so CLI agents can fetch and clone skills without carrying dashboard credentials.
</Note>

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/skills-repository-overview.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=a6602f26f38d05d0c61afb83fa1687bf" alt="Skills Repository landing page" width="1280" height="576" data-path="media/skills-repository/skills-repository-overview.png" />
</Frame>

## Create a skill

From the dashboard, open **Skills Repository** and click **New Skill** (or **Create Skill** from the empty-state page if no skills exist yet).

The editor uses a two-pane workspace. The left sidebar has three navigation buttons -- **Details**, **Metadata**, and **Extra Frontmatter** -- above the file tree. Clicking a button switches the right pane to the corresponding editor.

## 1. Fill the skill details

Click **Details** in the left sidebar to open the details pane. Fill in the fields that describe the skill:

| Field | What it does |
| - | - |
| **Name** | The stable skill identifier. Use lowercase letters, numbers, and hyphens. The name cannot be changed after creation. |
| **Description** | A short explanation shown in the dashboard and marketplaces. |
| **License** | Optional SPDX-style license identifier shown in the generated `SKILL.md` frontmatter, such as `MIT` or `Apache-2.0`. |
| **Compatibility** | Optional list of skill-aware harnesses this skill is intended to work with, such as Claude Code or Codex. |
| **Allowed tools** | Optional, experimental frontmatter that compatible harnesses may use to allow or restrict tool usage for the skill. |

Click **Metadata** to open the key-value table editor for optional metadata nested under `metadata:` in `SKILL.md`. Click **Extra Frontmatter** to open a JSON editor for additional top-level YAML frontmatter keys.

Version is not entered inline. You choose it in a dialog when you click **Create Skill**, right before publishing.

<Warning>
  Do not use reserved names like `all-skills`, `all`, `claude-code`, or `codex`. These are used by the serving and marketplace routes.
</Warning>

<Frame>
  <img src="https://mintcdn.com/bifrost/p9-XmQ1iM0_3mHtn/media/skills-repository/create-skill-details.png?fit=max&auto=format&n=p9-XmQ1iM0_3mHtn&q=85&s=a6449d77ea9abfe2e6dee119e828485d" alt="Two-pane skill editor showing Details pane with name, description, license, compatibility, and allowed tools fields" width="1280" height="787" data-path="media/skills-repository/create-skill-details.png" />
</Frame>
