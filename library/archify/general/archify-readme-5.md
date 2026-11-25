---
title: "archify README: Diagnose a repository"
category: general
audience: agent
tags: ["archify"]
source_url: https://github.com/tt-a1i/archify/blob/HEAD/README.md
last_reviewed: 2026-11-25
verified_against: "archify@aff5c2b (2026-11-26)"
task: "Use archify README: Diagnose a repository."
relates_to:
  - by-subject/archify/general/archify-readme.md
  - by-subject/archify/general/archify-readme-4.md
  - by-subject/archify/general/archify-readme-6.md
---

# archify README

> Source: https://github.com/tt-a1i/archify/blob/HEAD/README.md · Verified against: archify@aff5c2b (2026-11-26) · Last reviewed: 2026-11-25 · Task: Use archify README: Diagnose a repository.

## Diagnose a repository

<sub>CODE ANALYSIS · Built into the Skill, no extra install</sub>

| Dependency star map | 3D model of the same run |
|---|---|
| [Atlas star map: modules around a ring, file dependencies drawn across it, findings and coupling in the side panel](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/docs/USAGE.md) | [Atlas 3D: the most-depended-on module as the trunk, other modules branching at the height of their dependency layer](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/docs/USAGE.md) |

Architecture Diagnosis reads a repository and shows how it actually hangs together: dependency cycles, tightly coupled modules, complexity hotspots and layer-rule breaks, each linked to the source behind it, with a fix task you can hand back to your agent. Pair it with an architecture diagram and every component shows its issue count. JS/TS, Python, Java, Go, Rust, C and C++ are supported; the result is one offline HTML file.

```text
Use archify Code Analysis on this repository: show module coupling, dependency cycles and hotspots.
```

[Code Analysis guide](https://github.com/tt-a1i/archify/blob/HEAD/archify/modules/code-analysis/docs/USAGE.md)

## Walk through it as a story, or a pull request

<sub>STORY · PR WALKTHROUGH</sub>

- Story video. Ask your agent to add a guided story to any diagram. The page gains a Story mode with a timeline and captions, and Export → Story video records it at 1080p, 60 fps (WebM or MP4). Several diagrams can also be choreographed into one stage page or video. [Story authoring](https://github.com/tt-a1i/archify/blob/HEAD/archify/references/story-authoring.md)
- PR walkthrough. Ask your agent to explain a pull request or branch: Archify marks what changed directly on the diagram and can attach light and dark diagrams to a GitHub PR or GitLab MR. The default install includes the archify-pr Skill, which offers this while you prepare a PR, and only for material diffs. [PR review](https://github.com/tt-a1i/archify/blob/HEAD/archify/references/pr-review.md)

```text
Use archify to add a guided story to this diagram and export it as a video.
```

## Easy to extend. More ways to make it yours.

<sub>COMMUNITY STORIES · Selected examples shared by users</sub>

Keep building after the diagram is generated. Archify is open source and its output is standalone HTML. Ask your agent to adapt it, connect useful links, or add interactions for your own workflow. Community creations already span team collaboration, travel planning, legal citation checks, contract review, and incident retrospectives. These are just a few examples.

One user started with a hand-drawn multi-agent architecture, turned it into an interactive diagram, then added a Kimi execution pool through conversation. Others asked their agent to read a project and brought the resulting architecture into Feishu or DingTalk for team discussion.

Another user turned a Shanghai CityWalk guide into a four-day itinerary: switch between days, inspect a stop, and jump to Amap, Xiaohongshu, or Dianping. The author also added arrival check-ins and stop notes, turning the itinerary into a small tool to use during the trip. These extensions were added by the community author for this particular artifact.

[▶ Explore the interactive Shanghai CityWalk](https://archify.si/cases/community/shanghai-citywalk.html)

A community-created four-day Shanghai CityWalk itinerary

[▶ Try the interactive version](https://archify.si/cases/community/shanghai-citywalk.html) · Switch between D1–D4 and click a place to explore.

<sub>Community artifact · Shanghai CityWalk · Four days of routes and place links</sub>

## Download it. Open it. Explore it.

The output is a self-contained HTML file. Download it and open it in your browser to use the node details and path exploration included in that artifact. No Archify installation is needed to view it. Send the HTML to someone else and the interactions go with it; external websites and map links need a network connection.

[Explore the Shanghai CityWalk ↗](https://archify.si/cases/community/shanghai-citywalk.html) · [Download HTML ↓](https://github.com/tt-a1i/archify/raw/refs/heads/main/docs/cases/community/shanghai-citywalk.html)

<sub>Try switching between D1–D4, opening a place card, or following a map link. Times and place information reflect the author's original itinerary.</sub>
