---
title: "Claude Code on Vertex AI: Notes"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/claude-code-vertex.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Claude Code on Vertex AI: Notes."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-claude-code-vertex.md
---

# Claude Code on Vertex AI

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/claude-code-vertex.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use Claude Code on Vertex AI: Notes.

## Notes

- Pick a Claude model that is enabled in your Vertex project/region
  (e.g. claude-sonnet-4-6, claude-haiku-4-5).
- Streaming, tool use, and prompt caching all work through Headroom.
- Claude Code's server-side auto-mode classifier is supported only by the
  native Anthropic-compatible wire path. The Vertex translation path remains
  fail-open but may use Claude Code's billable client-side classifier fallback
  until a provider-native safeguard fixture is verified.
- Want to point at a private Vertex gateway instead of Google's host? Start the
  proxy with --vertex-api-url https://your-gateway and Headroom will forward there.
