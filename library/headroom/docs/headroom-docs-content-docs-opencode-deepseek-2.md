---
title: "OpenCode + DeepSeek: 6. Check savings"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode-deepseek.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@0d7d61d (2026-10-06)"
task: "Use OpenCode + DeepSeek: 6. Check savings."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-deepseek.md
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-deepseek-3.md
---

# OpenCode + DeepSeek

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode-deepseek.mdx · Verified against: headroom@0d7d61d (2026-10-06) · Last reviewed: 2026-11-25 · Task: Use OpenCode + DeepSeek: 6. Check savings.

## 6. Check savings

```bash
curl http://127.0.0.1:8787/stats | python3 -m json.tool | grep -A5 compression
```

Or open the dashboard at [http://127.0.0.1:8787/dashboard](http://127.0.0.1:8787/dashboard).

## Thinking mode (reasoning)

Both models support thinking mode natively, and DeepSeek enables it by default.
This replaces the deprecated deepseek-reasoner (R1) model.
See [DeepSeek's thinking mode docs](https://api-docs.deepseek.com/guides/thinking_mode)
for details on switching between thinking and non-thinking modes.

## "Authentication Fails" / Unauthorized

The apiKey in OpenCode's config is missing or wrong. OpenCode must send the
API key to the proxy, and the proxy forwards it to DeepSeek. Make sure
"apiKey": "sk-..." is set under options.

## Models don't appear under "Headroom Proxy"

1. Verify the proxy is running: curl http://127.0.0.1:8787/health
2. Check which models the proxy exposes: curl -s http://127.0.0.1:8787/v1/models -H "Authorization: Bearer sk-your-key"
3. Make sure your config model IDs match exactly what the proxy returns
4. Don't use both opencode.json and opencode.jsonc in the same config directory — use one file

## Models appear but requests fail

You ran headroom wrap opencode without telling it about DeepSeek. Without an
explicit upstream the proxy it starts forwards OpenAI-compatible traffic to
OpenAI, so wrap leaves the apiKey and models entries from step 4 out of the
headroom provider rather than send your DeepSeek key there. Pass
--openai-api-url as shown in the next section, or launch OpenCode directly
with opencode against the proxy you started in step 3.

## I used headroom wrap opencode and get "Incorrect API key provided"

```
Incorrect API key provided: sk-13005***********************898d.
You can find your API key at https://platform.openai.com/account/api-keys.
```

That 401 comes from OpenAI, not DeepSeek. headroom wrap opencode starts
the proxy for you, and unless it is told otherwise the proxy forwards
OpenAI-compatible traffic to its default upstream, https://api.openai.com/v1.
Your DeepSeek key is then presented to OpenAI, which rejects it and points you
at a dashboard for a key you never had.

Pass the upstream to wrap, exactly like headroom proxy --openai-api-url:

```bash
headroom wrap opencode --openai-api-url https://api.deepseek.com/v1
```

The equivalent environment variable also works, and is honored by both
commands:

```bash
OPENAI_TARGET_API_URL=https://api.deepseek.com/v1 headroom wrap opencode
```

If a proxy is already running on the port with a different upstream, stop it
first (headroom unwrap opencode) — wrap will not silently re-point a proxy
that other clients may be sharing.

## When is headroom wrap opencode safe?

- Safe as-is when your traffic goes to the default upstreams — OpenAI
  (api.openai.com) or Anthropic (api.anthropic.com).
- Needs --openai-api-url (or OPENAI_TARGET_API_URL) for any third-party
  OpenAI-compatible provider: DeepSeek, Together, OpenRouter, Groq, a
  self-hosted gateway, and so on.
- Keep the step 4 provider entries. OpenCode only offers the
  headroom/<id> models listed under provider.headroom.models, and DeepSeek
  needs your key in options.apiKey (for example "{env:DEEPSEEK_API_KEY}").
  With --openai-api-url, wrap keeps both. It rewrites the provider's npm,
  name and baseURL and adds its default gpt-4o and gpt-4.1 ids next to
  your models. Without the flag it leaves your key and models out, because the
  proxy would forward them to OpenAI.

## "headroom" command not found

uv tool install puts binaries in ~/.local/bin/. Add it to your PATH:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

## Output shaping shows no savings

Output savings are measured against a learned baseline (it compares "what the
model actually emitted" vs "what it would have emitted unshaped"). After a few
sessions, run:

```bash
headroom learn --verbosity --apply
```

This builds the baseline, and /stats will show output savings numbers. The
shaper is active immediately — the numbers just need calibration.
