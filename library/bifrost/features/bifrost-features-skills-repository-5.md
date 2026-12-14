---
title: "Skills Repository: Install skills from the marketplace"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Skills Repository: Install skills from the marketplace."
relates_to:
  - by-subject/bifrost/features/bifrost-features-skills-repository.md
  - by-subject/bifrost/features/bifrost-features-skills-repository-4.md
  - by-subject/bifrost/features/bifrost-features-skills-repository-6.md
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Skills Repository: Install skills from the marketplace.

## Install skills from the marketplace

After registration, each skill appears as its own plugin using the name:

```text theme={null}
bifrost-{skill-name}
```

For example, a skill named review-migrations is exposed as:

```text theme={null}
bifrost-review-migrations
```

Claude Desktop, Cowork, and Claude Code show each Bifrost skill as a separate installable plugin after the marketplace is registered.

Claude Code showing individual Bifrost skill plugins

Codex exposes the same plugins through its CLI flow.

Codex CLI showing individual Bifrost skill plugins

If you use the Codex desktop app, the registered marketplace appears there too, with the same individual skills available to install.

Codex desktop app showing individual Bifrost skill plugins

## Use the all-skills plugin

Bifrost also exposes a synthetic plugin:

```text theme={null}
bifrost-all-skills
```

Install this when a harness should receive every currently served skill from the repository. The generated plugin contains each skill under:

```text theme={null}
skills/{skill-name}/SKILL.md
skills/{skill-name}/{attached-files}
```

### How all-skills versioning works

The bifrost-all-skills plugin has its own version. Bifrost maintains it automatically:

| Repository event | All-skills bump |
| - | - |
| First skill is published | 0.0.0 → 1.0.0 |
| Another skill is added | Minor |
| A skill is deleted | Major |
| A served skill gets a patch bump | Patch |
| A served skill gets a minor bump | Minor |
| A served skill gets a major bump | Major |
| Served version is shifted | Patch |

The dashboard also provides a manual patch/minor/major bump control as an escape hatch if a marketplace needs to be nudged to refresh.

All-skills version display and manual bump control

## Maintain skills through the API

> [accordion] Use the Skills API for automation
>
> Use the dashboard for interactive editing, and use the API when you want to sync skills from CI, an internal admin panel, or another source of truth.
>
> ### API workflow
>
> * Create the skill and its first version with [Create skill](https://docs.getbifrost.ai/api-reference/skills/create-skill.md). Include the SKILL.md body, frontmatter fields, version, and any files that should be attached to that first version.
>
> * For file attachments, pass file entries directly in the create/update request. Use inline text, URLs, data URLs, or an upload_id.
>
> > [!NOTE]
> >
> > Use [Upload skill file](https://docs.getbifrost.ai/api-reference/skills/upload-skill-file.md) when you need to upload a local/binary file first. The upload response gives you an upload_id that you can attach in [Create skill](https://docs.getbifrost.ai/api-reference/skills/create-skill.md) or [Update skill](https://docs.getbifrost.ai/api-reference/skills/update-skill.md).
>
> * Create new immutable versions with [Update skill](https://docs.getbifrost.ai/api-reference/skills/update-skill.md). Use save without serving when you want to stage a version, and save and serve when the marketplace should switch to it immediately.
>
> * Inspect the currently served skill with [Get skill](https://docs.getbifrost.ai/api-reference/skills/get-skill.md). Pass the version query parameter to load a specific historical snapshot.
>
> * Inspect the full version history with [List skill versions](https://docs.getbifrost.ai/api-reference/skills/list-skill-versions.md). Use the search query parameter to filter by version string when you only need a specific release or prefix.
>
> * Roll the serving version back or forward with [Shift served skill version](https://docs.getbifrost.ai/api-reference/skills/shift-served-skill-version.md).
>

## Maintain skills through the API (cont. 1)

> * Track or nudge the bundled plugin with [Get all-skills version](https://docs.getbifrost.ai/api-reference/skills/get-all-skills-version.md) and [Bump all-skills version](https://docs.getbifrost.ai/api-reference/skills/bump-all-skills-version.md).
>
> > [!NOTE]
> >
> > The API reference contains the exact request and response shapes. Keep this page as the product workflow, and use the reference pages when wiring automation.
