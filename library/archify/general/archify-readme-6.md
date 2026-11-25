---
title: "archify README: Community and recognition"
category: general
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use archify README: Community and recognition."
relates_to:
  - by-subject/archify/general/archify-readme.md
  - by-subject/archify/general/archify-readme-5.md
  - by-subject/archify/general/archify-readme-7.md
---

# archify README

> Source: https://github.com/tt-a1i/archify/blob/HEAD/README.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use archify README: Community and recognition.

## Community and recognition

- #1 on GitHub Trending's weekly, all-language repository list. [Ranking screenshot published by the creator on September 1, 2026](https://x.com/t20000622yy/status/2094656813576880285), with all languages and “This week” selected.
- Featured and interviewed by QbitAI. [Project feature](https://www.qbitai.com/2026/09/482469.html) · [The developer's story](https://www.qbitai.com/2026/09/488519.html).
- Shared with developer communities. [midudev's post](https://x.com/midudev/status/2094425974406320207).

<sub>A selection of public coverage, community shares, and historical milestones. Follow the links for dates and sources.</sub>

## Preview

<details>
<summary>Themes, exports, and share cards</summary>

Same diagram, two themes, one click to switch:

| Dark | Light |
|---|---|
| Dark theme | Light theme |

The Export menu copies PNG to the clipboard and downloads static or motion formats:

Export menu

After tracing a route, Export → Route Share Card downloads that authored path as a 1200×630 PNG with the full diagram retained for context.

Route Share Card showing the exact Users to API Server path with the full architecture retained as context

After tracing authored Upstream or Downstream reach, Export → Reach Share Card captures that exact reading without claiming runtime impact.

MCO downstream Reach Share Card showing authored relationships from Command Router

Open [examples/web-app.html](https://github.com/tt-a1i/archify/blob/HEAD/examples/web-app.html) locally to try the complete viewer.

</details>

## Quick start

Current stable version: v3.3.2. See [Changelog](https://github.com/tt-a1i/archify/blob/HEAD/CHANGELOG.md#332--2026-11-25).

## 1. Install

With an AI agent

Paste this to your agent:

```text
Install Archify for me by reading https://raw.githubusercontent.com/tt-a1i/archify/main/llms.txt
```

Or install without prompts. Pass one agent, or repeat --agent for every switcher target (cursor, codex, claude-code, opencode, github-copilot). --copy copies the skill instead of symlinking:

Cursor only:

```bash
npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent cursor --global --copy --yes
```

Or, only if you want all five agents:

```bash
npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent cursor --agent codex --agent claude-code --agent opencode --agent github-copilot --global --copy --yes
```

The default install includes the archify-pr companion. It stays silent for docs, lockfiles, formatting and other small changes and offers a diagram only for material diffs while you prepare a PR. Add [archify pr: on-demand] to your agent's global rules file to disable those offers. To keep only /archify, remove the companion with npx -y skills@latest remove archify-pr --agent cursor --global --yes (omit --global for a project-only install). If you already have only /archify, add the companion with npx -y skills@latest add https://archify.si --skill archify-pr --agent cursor --global --copy --yes.

<details>
<summary>More installation options and update-check details</summary>

To try without installing:

```bash
npx skills use tt-a1i/archify@archify --agent codex
```

[DSH community opt-in](https://github.com/tt-a1i/archify/blob/HEAD/integrations/deepseek-harness/README.md): dsh plugin --profile web add @tt-a1i/archify-dsh@1.2.0

The [agent switcher](https://archify.si/start.html?agent=cursor&type=architecture) covers cursor, codex, claude-code, opencode, and github-copilot.
