---
title: "Agent Memory for local Codex: Public directory submission"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/codex-local.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Agent Memory for local Codex: Public directory submission."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local.md
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local-3.md
---

# Agent Memory for local Codex

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/codex-local.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Agent Memory for local Codex: Public directory submission.

## Public directory submission

npm run plugin:pack:codex writes three versioned archives.

| Archive | Contents | Intended use |
| --- | --- | --- |
| agentmemory-codex-local | Skills, MCP bridge and hooks | Local plugin and native capture tests |
| agentmemory-codex-review | Skills and MCP bridge | Local stdio review once eligibility is confirmed |
| agentmemory-codex-skills | Skills with separate setup instructions | Skills-only distribution |

Check the [submission guide](https://developers.openai.com/plugins/deploy/submission)
before a new upload. Confirm local stdio support and the reviewer environment
before sending the review archive. Approval for skills alone does not establish
eligibility for a local server or hooks.

Use the [submission checklist](https://github.com/rohitg00/agentmemory/blob/main/docs/plugins/codex-submission.md)
for reviewer scenarios, privacy, terms, support and demo requirements. Rebuild
and repeat the artifact tests on the release commit before distributing.

Sources checked October 1, 2026:

- [Packaging and local runtime](https://developers.openai.com/plugins/build/plugins)
- [Submission requirements](https://developers.openai.com/plugins/deploy/submission)
- [Local MCP eligibility](https://developers.openai.com/plugins/guides/submit-claude-plugin)
- [Codex hooks](https://learn.chatgpt.com/docs/hooks)
