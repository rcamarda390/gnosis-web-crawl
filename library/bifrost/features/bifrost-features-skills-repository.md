---
title: "Skills Repository"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Skills Repository."
relates_to:
  - by-subject/bifrost/features/bifrost-features-skills-repository-2.md
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Skills Repository.

> Create, version, and publish Agent Skills from Bifrost, then install them in Claude Code, Codex, and other skill-aware harnesses.

## Overview

The Skills Repository turns Bifrost into a central place to manage [Agent Skills](https://agentskills.io): reusable SKILL.md instructions plus any supporting files an agent needs.

Use it when you want to:

* create and maintain skills from the Bifrost dashboard
* attach reference files, examples, scripts, or assets to a skill
* publish immutable versions with SemVer
* register Bifrost as a skills marketplace for Claude Code and Codex
* install either one skill at a time or the bundled bifrost-all-skills plugin

> [!NOTE]
>
> Management actions are authenticated and permission-gated. Marketplace and download URLs are public so CLI agents can fetch and clone skills without carrying dashboard credentials.

Skills Repository landing page

## Create a skill

From the dashboard, open Skills → Skills Repository and click New Skill (or Create Skill from the empty-state page if no skills exist yet).

The editor uses a two-pane workspace. The left sidebar has three navigation buttons -- Details, Metadata, and Extra Frontmatter -- above the file tree. Clicking a button switches the right pane to the corresponding editor.

## 1. Fill the skill details

Click Details in the left sidebar to open the details pane. Fill in the fields that describe the skill:

| Field | What it does |
| - | - |
| Name | The stable skill identifier. Use lowercase letters, numbers, and hyphens. The name cannot be changed after creation. |
| Description | A short explanation shown in the dashboard and marketplaces. |
| License | Optional SPDX-style license identifier shown in the generated SKILL.md frontmatter, such as MIT or Apache-2.0. |
| Compatibility | Optional list of skill-aware harnesses this skill is intended to work with, such as Claude Code or Codex. |
| Allowed tools | Optional, experimental frontmatter that compatible harnesses may use to allow or restrict tool usage for the skill. |

Click Metadata to open the key-value table editor for optional metadata nested under metadata: in SKILL.md. Click Extra Frontmatter to open a JSON editor for additional top-level YAML frontmatter keys.

Version is not entered inline. You choose it in a dialog when you click Create Skill, right before publishing.

> [!WARNING]
>
> Do not use reserved names like all-skills, all, claude-code, or codex. These are used by the serving and marketplace routes.

Two-pane skill editor showing Details pane with name, description, license, compatibility, and allowed tools fields

## 2. Write the SKILL.md body

Click the SKILL.md node in the file tree on the left sidebar to open the markdown editor. The editor stores only the Markdown body of SKILL.md. Bifrost generates the YAML frontmatter from the fields above, then appends this body underneath it.

The editor has Edit and Preview tabs so you can switch between writing and previewing the rendered output.

Use this space for the instructions that should load after a harness activates the skill. Keep discovery fields such as name, description, license, compatibility, allowed tools, and metadata in the sidebar panes.

For the canonical guidance on writing effective Agent Skills, use the Agent Skills docs:

* [Agent Skills specification](https://agentskills.io/specification)
* [Skill creator best practices](https://agentskills.io/skill-creation/best-practices)
* [Optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions)

> [!NOTE]
>
> If your skill depends on supporting files, upload them in the file manager below and reference them from the body with @.

SKILL.md markdown editor
