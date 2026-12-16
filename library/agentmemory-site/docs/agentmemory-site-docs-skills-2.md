---
title: "Skills: \"Extracted a skill\" in the live feed"
category: docs
audience: agent
tags: ["agentmemory-site"]
source_url: https://www.agent-memory.dev/docs/skills.md
last_reviewed: 2026-12-16
verified_against: "www.agent-memory.dev/docs snapshot 2026-12-16"
task: "Use Skills: \"Extracted a skill\" in the live feed."
relates_to:
  - by-subject/agentmemory-site/docs/agentmemory-site-docs-skills.md
---

# Skills

> Source: https://www.agent-memory.dev/docs/skills.md · Verified against: www.agent-memory.dev/docs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Skills: "Extracted a skill" in the live feed.

## "Extracted a skill" in the live feed

The viewer's live feed shows audit events. "Extracted a skill" is the label for the skill\_extract event. It does not mean that a new SKILL.md file was written.
The event comes from the end of a session when all of these are true:
\* An LLM provider is chosen (AGENTMEMORY\_LLM\_PROVIDER with its key, or AGENTMEMORY\_ALLOW\_AGENT\_SDK=true).
\* Consolidation is on and due.
\* The session is complete, has a summary, and has at least 3 observations.
agentmemory then asks the LLM to turn the session into a procedure: a trigger, two or more steps, and an expected outcome. If the session shows no clear procedure, nothing is saved and no event is written. If the same procedure exists already, agentmemory makes it stronger instead of adding a copy. The event is written in both cases.
The result is a procedural memory. GET /agentmemory/procedural lists them.
