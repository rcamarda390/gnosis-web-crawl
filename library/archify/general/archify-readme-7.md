---
title: "archify README: 1. Install (cont. 1)"
category: general
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use archify README: 1. Install (cont. 1)."
relates_to:
  - by-subject/archify/general/archify-readme.md
  - by-subject/archify/general/archify-readme-6.md
  - by-subject/archify/general/archify-readme-8.md
---

# archify README

> Source: https://github.com/tt-a1i/archify/blob/HEAD/README.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use archify README: 1. Install (cont. 1).

## 1. Install (cont. 1)

Archify may GET the fixed stable manifest solely to show an optional reminder; it never downloads or installs updates. Successful checks wait about 24 hours (±20%); active use retries failures after 6, then 24 hours. The server sees normal HTTP metadata (IP and time), but receives no version, Agent, project data, prompts, account/device ID, or ETag. You decide whether and when to update. Set ARCHIFY_UPDATE_CHECK_DISABLED=1 to disable networking and reminder-state writes. A slow check can finish in the background and show its reminder on the next delivery. When an update is known, delivered pages show a dismissible notice in the top bar on wide diagrams when space allows, and in the footer otherwise. The notice works offline and makes zero network requests. It includes a one-click copy button for an Agent update prompt and a release notes link. Pass --no-update-notice or set ARCHIFY_UPDATE_NOTICE_DISABLED=1 to keep pages unchanged.

</details>

## Stay updated

- Get release notifications: select Watch → Custom → Releases at the top of this GitHub repository. Starring the project does not subscribe you to release notifications.
- See what changed: [Release notes](https://github.com/tt-a1i/archify/releases).
- Use a feed reader: [Subscribe to the release feed](https://github.com/tt-a1i/archify/releases.atom).

Installations with the update checker also check for newer stable releases during diagram delivery and can show a reminder. Older installations without the checker need a manual update to gain this feature. You choose whether and when to upgrade; Archify never installs updates automatically.

## 2. Start from a description — no repository required

```text
Use Archify to draw: Browser -> API -> Redis cache -> PostgreSQL fallback.
```

For source evidence, open a repository and ask:

```text
Analyze this repository, then use archify to create a high-level runtime architecture diagram.
Show 8–12 core components, one primary path, external dependencies, and trust boundaries.
Put supporting detail in cards instead of adding more edges.
```

Archify’s built-in Architecture Diagnosis maps repository dependencies as a radial star map and a rotatable 3D model. It also shows issue counts on each component of your architecture diagram, with links to the source behind findings such as dependency cycles and dependencies missing from the diagram. After delivering a repository-backed architecture diagram, Archify ends its summary with what Diagnosis can do, and the diagram has a Code Analysis button that explains it. Diagnosis starts only if you say yes. It runs from the installed Skill with no extra install step. See the [Code Analysis guide](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/docs/USAGE.md).

```text
Use archify Code Analysis on this repository: show module coupling, dependency cycles and hotspots.
```

## 3. Refine in chat

Continue with focused requests such as add Redis, move auth to the left, or highlight the rollback path. Archify keeps the typed source available for targeted iteration.

## Try it in DeepSeek Harness

<p align="center"><a href="integrations/deepseek-harness/README.md"><img src="docs/assets/archify-dsh-lockup.svg" alt="Archify × DSH" width="440" /></a></p>

Archify also runs in [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) (DSH) through @tt-a1i/archify-dsh, a community plugin. Version 1.2.0 bundles the Archify 3.3.0 Skill, so one command adds diagrams, one-page answers and Code Analysis to your dsh sessions:

```bash
dsh plugin --profile web add @tt-a1i/archify-dsh@1.2.0
```

Then ask: Use the archify skill to map this repository's runtime architecture.

<p align="center"><a href="integrations/deepseek-harness/README.md#install"><img src="https://img.shields.io/badge/Try_Archify_%C3%97_DSH-Install_guide_%E2%86%92-0856F5?style=for-the-badge" alt="Try Archify × DSH: install guide" /></a></p>

<sub>Community integration for the developer-preview @deepseek-ai/dsh@0.2.2-rc.5 on Node ^22.19.0 || >=24.0.0. Not an official DeepSeek product. See the [install guide](https://github.com/tt-a1i/archify/blob/HEAD/integrations/deepseek-harness/README.md) for compatibility, upgrades and removal.</sub>
