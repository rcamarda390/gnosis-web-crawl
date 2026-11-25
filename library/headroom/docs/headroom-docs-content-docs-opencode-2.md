---
title: "OpenCode Integration: Adding models"
category: docs
audience: agent
tags: ["headroom"]
source_url: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode.mdx
last_reviewed: 2026-11-25
verified_against: "headroom@d2014cb (2026-11-25)"
task: "Use OpenCode Integration: Adding models."
relates_to:
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode.md
  - by-subject/headroom/docs/headroom-docs-content-docs-opencode-3.md
---

# OpenCode Integration

> Source: https://github.com/headroomlabs-ai/headroom/blob/HEAD/docs/content/docs/opencode.mdx · Verified against: headroom@d2014cb (2026-11-25) · Last reviewed: 2026-11-25 · Task: Use OpenCode Integration: Adding models.

## Adding models

OpenCode only resolves headroom/<id> for ids listed under the headroom
provider. Add your own with the repeatable --extra-model flag, in the format
id[=name[=context_window[=output_limit]]]:

```bash
headroom wrap opencode \
  --openai-api-url https://openrouter.ai/api/v1 \
  --extra-model "deepseek/deepseek-chat:free=DeepSeek Free=65536" \
  --extra-model "qwen2.5-coder:7b"
```

Fields are separated by = because model ids often contain : (Ollama
name:tag, OpenRouter :free). name defaults to the id, context_window to
200000, and output_limit to 16384 or the context window, whichever is
smaller. An id that matches a built-in model replaces its entry.

To keep the same models on every wrap, set HEADROOM_OPENCODE_EXTRA_MODELS to
a comma-separated list of specs. Names in the variable can't contain a comma.
When both are set, --extra-model wins for the same id.

With --openai-api-url, wrap also keeps the model ids already listed under the
headroom provider in opencode.json. Wrap records the ids it added in
opencode.json.headroom-managed.json, so the next wrap drops an extra model you
no longer pass and keeps the ones you added yourself.

headroom unwrap opencode uses the same record: it removes the model ids and
the proxy base URL Headroom wrote, keeps everything else in the file, and
deletes the config file when Headroom created it and nothing else is left in
it.

## Environment Variables

| Variable | Description |
|---|---|
| OPENCODE_CONFIG_CONTENT | JSON payload with provider, plugin, and optional local MCP config injected by wrap |
| HEADROOM_PROXY_URL | Proxy URL passed to Headroom MCP when a non-default port is used, and to the native plugin when configured |
| OPENAI_TARGET_API_URL | Upstream for OpenAI-compatible traffic when --openai-api-url is not passed; defaults to https://api.openai.com/v1 |
| HEADROOM_OPENCODE_EXTRA_MODELS | Comma-separated --extra-model specs added to the headroom provider on every wrap |
| HEADROOM_OPENCODE_EXCLUDE_HOSTS | Comma-separated hosts (and their subdomains) the native plugin sends straight upstream instead of through the proxy, for example opencode.ai,.corp.internal |

## Failure Learning

headroom learn supports OpenCode as a scan target. It reads past sessions from the newer of ~/.local/share/opencode/opencode-local.db and ~/.local/share/opencode/opencode.db, or from HEADROOM_OPENCODE_DB when you set an explicit override, and writes corrections to your project's AGENTS.md.

```bash
headroom learn --agent opencode --apply
```

See [Failure Learning](https://github.com/docs/failure-learning) for details on the learn system.

## Persistent Installs

headroom install supports OpenCode as a target for persistent provider wiring. Use provider scope when you want Headroom to edit opencode.json directly:

```bash
headroom install apply --preset persistent-service --scope provider --providers manual --target opencode
```

This writes the Headroom provider into ~/.config/opencode/opencode.json and keeps the proxy running on port 8787.

The default user scope only writes shell environment configuration. For OpenCode, direct provider config requires --scope provider.
