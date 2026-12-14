---
title: "Skills Repository: Quick mental model"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/skills-repository.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Skills Repository: Quick mental model."
relates_to:
  - by-subject/bifrost/features/bifrost-features-skills-repository.md
  - by-subject/bifrost/features/bifrost-features-skills-repository-5.md
---

# Skills Repository

> Source: https://docs.getbifrost.ai/features/skills-repository.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Skills Repository: Quick mental model.

## Quick mental model

* A skill is the stable identity.
* Every save creates an immutable version.
* Files belong to versions so older installs remain reproducible.
* The served version is what marketplaces expose.
* Individual marketplace plugins install one skill.
* bifrost-all-skills installs every served skill and is versioned automatically.
