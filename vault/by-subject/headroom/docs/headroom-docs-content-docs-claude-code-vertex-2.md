---
title: "Claude Code on Vertex AI: Alternative: let Headroom talk to Vertex for you"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/claude-code-vertex.mdx
last_reviewed: 2026-10-06
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use Claude Code on Vertex AI: Alternative: let Headroom talk to Vertex for you."
relates_to: ["headroom-docs-content-docs-claude-code-vertex"]
---

# Claude Code on Vertex AI

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/claude-code-vertex.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-10-06 · Task: Use Claude Code on Vertex AI: Alternative: let Headroom talk to Vertex for you.

## Alternative: let Headroom talk to Vertex for you

If you'd rather **not** run Claude Code in Vertex mode, you can have Headroom be the
translator instead: Claude Code speaks plain Anthropic to Headroom, and Headroom
calls Vertex on your behalf.

```bash
export HEADROOM_BACKEND=litellm-vertex_ai     # note the _ai suffix
export HEADROOM_REGION=us-east5
export VERTEXAI_PROJECT=<your-gcp-project>
export GOOGLE_APPLICATION_CREDENTIALS=/path/sa.json   # or gcloud ADC
export ANTHROPIC_API_KEY=placeholder          # Claude Code needs *a* key to start
headroom wrap claude --backend litellm-vertex_ai --region us-east5
```

The native Vertex-mode flow above is recommended — it keeps your existing GCP auth
and has the smallest moving parts. Use this alternative only if you can't set
`CLAUDE_CODE_USE_VERTEX`.

## Notes

- Pick a Claude model that is enabled in your Vertex project/region
  (e.g. `claude-sonnet-4-6`, `claude-haiku-4-5`).
- Streaming, tool use, and prompt caching all work through Headroom.
- Claude Code's server-side auto-mode classifier is supported only by the
  native Anthropic-compatible wire path. The Vertex translation path remains
  fail-open but may use Claude Code's billable client-side classifier fallback
  until a provider-native safeguard fixture is verified.
- Want to point at a private Vertex gateway instead of Google's host? Start the
  proxy with `--vertex-api-url https://your-gateway` and Headroom will forward there.
