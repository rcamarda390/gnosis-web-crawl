---
title: "Skills Repository: Use the all-skills plugin"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Skills Repository: Use the all-skills plugin."
relates_to: ["bifrost-features-skills-repository", "bifrost-features-skills-repository-6"]
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Skills Repository: Use the all-skills plugin.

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

The `bifrost-all-skills` plugin has its own version. Bifrost maintains it automatically:

| Repository event | All-skills bump |
| - | - |
| First skill is published | `0.0.0` → `1.0.0` |
| Another skill is added | Minor |
| A skill is deleted | Major |
| A served skill gets a patch bump | Patch |
| A served skill gets a minor bump | Minor |
| A served skill gets a major bump | Major |
| Served version is shifted | Patch |

The dashboard also provides a manual patch/minor/major bump control as an escape hatch if a marketplace needs to be nudged to refresh.

<Frame>
  <img src="https://mintcdn.com/bifrost/z_smvk2Od732bRg1/media/skills-repository/all-skills-version-bump.png?fit=max&auto=format&n=z_smvk2Od732bRg1&q=85&s=b7d37396c041e3926a1f60a52cf8331d" alt="All-skills version display and manual bump control" width="1216" height="444" data-path="media/skills-repository/all-skills-version-bump.png" />
</Frame>

## Maintain skills through the API

<Accordion title="Use the Skills API for automation">
  Use the dashboard for interactive editing, and use the API when you want to sync skills from CI, an internal admin panel, or another source of truth.

  ### API workflow

  * Create the skill and its first version with [Create skill](/api-reference/skills/create-skill). Include the `SKILL.md` body, frontmatter fields, version, and any files that should be attached to that first version.
  * For file attachments, pass file entries directly in the create/update request. Use inline text, URLs, data URLs, or an `upload_id`.

  <Info>
    Use [Upload skill file](/api-reference/skills/upload-skill-file) when you need to upload a local/binary file first. The upload response gives you an `upload_id` that you can attach in [Create skill](/api-reference/skills/create-skill) or [Update skill](/api-reference/skills/update-skill).
  </Info>

  * Create new immutable versions with [Update skill](/api-reference/skills/update-skill). Use **save without serving** when you want to stage a version, and **save and serve** when the marketplace should switch to it immediately.
  * Inspect the currently served skill with [Get skill](/api-reference/skills/get-skill). Pass the `version` query parameter to load a specific historical snapshot.
  * Inspect the full version history with [List skill versions](/api-reference/skills/list-skill-versions). Use the `search` query parameter to filter by version string when you only need a specific release or prefix.
  * Roll the serving version back or forward with [Shift served skill version](/api-reference/skills/shift-served-skill-version).
  * Track or nudge the bundled plugin with [Get all-skills version](/api-reference/skills/get-all-skills-version) and [Bump all-skills version](/api-reference/skills/bump-all-skills-version).

## Maintain skills through the API (cont. 1)

  <Note>
    The API reference contains the exact request and response shapes. Keep this page as the product workflow, and use the reference pages when wiring automation.
  </Note>
</Accordion>

## Quick mental model

* A skill is the stable identity.
* Every save creates an immutable version.
* Files belong to versions so older installs remain reproducible.
* The served version is what marketplaces expose.
* Individual marketplace plugins install one skill.
* `bifrost-all-skills` installs every served skill and is versioned automatically.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
