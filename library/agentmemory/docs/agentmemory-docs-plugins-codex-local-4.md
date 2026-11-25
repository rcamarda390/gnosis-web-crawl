---
title: "Agent Memory for local Codex: Public directory submission"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/plugins/codex-local.md
last_reviewed: 2026-11-25
verified_against: "agentmemory@5c9e2e6 (2026-11-18)"
task: "Use Agent Memory for local Codex: Public directory submission."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local.md
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-local-3.md
---

# Agent Memory for local Codex

> Source: https://github.com/rohitg00/agentmemory/blob/HEAD/docs/plugins/codex-local.md · Verified against: agentmemory@5c9e2e6 (2026-11-18) · Last reviewed: 2026-11-25 · Task: Use Agent Memory for local Codex: Public directory submission.

## Public directory submission

npm run plugin:pack:codex writes three archives. agentmemory-codex-skills
carries the 17 skills and nothing else, which is what the directory's skills-only
upload path accepts; its README tells users to run agentmemory connect codex
so the skills find the memory tools. agentmemory-codex-review keeps MCP and
skills but no lifecycle hooks. It is a preparation artifact, not a
submission-ready claim. OpenAI's standard public flow currently expects a
production HTTPS MCP server. Its guide directs authors who need local MCP to
contact OpenAI for support. Confirm local stdio eligibility and the supported
test environment before submitting that archive. Removing hooks does not remove
that requirement.

Once eligibility is confirmed: select a verified developer identity in the
[plugin dashboard](https://platform.openai.com/plugins), upload the complete MCP
package, resolve validation findings, supply five positive and three negative
tested scenarios plus an accessible demo, and submit for review. Publish after
approval. Privacy, terms, support details, and any required review access must be
real and accessible; this build does not invent those URLs or credentials.

See the repository's docs/plugins/codex-submission.md for the local-support brief
and proposed reviewer scenarios. Rebuild against the final release commit after
pending PRs merge, align runtime and manifest versions, and repeat artifact tests.

Sources checked October 1, 2026:

- [Packaging and local runtime](https://developers.openai.com/plugins/build/plugins)
- [Submission requirements](https://developers.openai.com/plugins/deploy/submission)
- [Local MCP eligibility](https://developers.openai.com/plugins/guides/submit-claude-plugin)
- [Codex hooks](https://learn.chatgpt.com/docs/hooks)
