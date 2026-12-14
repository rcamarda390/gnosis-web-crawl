---
title: "Local MCP submission preparation: Release gates"
category: docs
audience: agent
tags: ["agentmemory"]
source_url: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/codex-submission.md
last_reviewed: 2026-12-14
verified_against: "agentmemory@d82d75d (2026-12-13)"
task: "Use Local MCP submission preparation: Release gates."
relates_to:
  - by-subject/agentmemory/docs/agentmemory-docs-plugins-codex-submission.md
---

# Local MCP submission preparation

> Source: https://github.com/rohitg00/agentmemory/blob/v0.9.36/docs/plugins/codex-submission.md · Verified against: agentmemory@d82d75d (2026-12-13) · Last reviewed: 2026-12-14 · Task: Use Local MCP submission preparation: Release gates.

## Release gates

- Run npm run plugin:pack:codex from the final release commit. Match the
  runtime and manifest versions and record the revision and hashes in
  dist/plugins/build-info.json.
- Validate the packaged bridge over stdio and HTTP, then install it in a clean
  Codex CLI and desktop profile. Verify a save and recall across a restart. Test
  capture separately with the hook-enabled local package.
- Run npm run plugin:verify:published after publishing matched versions; a
  successful source build does not establish npm compatibility.
- Test Claude Code and Codex against the same isolated daemon for handoff.
  AGENTMEMORY_TEST_III=/absolute/path/to/iii npm run test:plugin:live exercises
  their MCP entry points and packaged hook scripts. It does not replace a host UI
  test or the recorded walkthrough.
- Record all eight reviewer scenarios, including tool errors and provenance.
- Fill in accessible privacy and terms URLs, support details, and the demo URL.
  Use synthetic data; provide review access separately if requested.
- Obtain OpenAI's local-MCP eligibility instructions, then upload the review ZIP
  and resolve dashboard checks. Do not submit the hook-containing local ZIP to a
  flow that disallows lifecycle hooks.

[Official submission guide](https://developers.openai.com/plugins/deploy/submission)
and [local MCP conversion guidance](https://developers.openai.com/plugins/guides/submit-claude-plugin)
were checked October 1, 2026. Recheck before submission.
