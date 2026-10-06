---
title: "Set up Codex CLI with Amazon Bedrock: Model listing and the Codex model picker"
category: runbooks
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/runbooks/codex-bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Set up Codex CLI with Amazon Bedrock: Model listing and the Codex model picker."
relates_to: ["bifrost-runbooks-codex-bedrock", "bifrost-runbooks-codex-bedrock-2"]
---

# Set up Codex CLI with Amazon Bedrock

> Source: https://docs.getbifrost.ai/runbooks/codex-bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Set up Codex CLI with Amazon Bedrock: Model listing and the Codex model picker.

## Model listing and the Codex model picker

The behavior in this section applies when Codex is configured directly without Edge. Bifrost's model endpoint and Codex's interactive picker are separate behaviors:

* `GET /openai/v1/models` is the model list exposed by the Bifrost virtual key.
* The current Codex slash command is `/model`.
* Codex's `/model` picker is primarily populated from the Codex model catalog. A successful Bifrost model-list response does not guarantee that every Bifrost deployment will appear in the picker.
* Passing `bedrock/gpt-5.5` explicitly is the deterministic setup even when the picker does not list it.

<Warning>
  Do not select an unrelated bundled model while `model_provider = "bifrost_bedrock"` is active. Codex sends the selected model through the same Bifrost provider. If Bifrost cannot map that model, the request can fail with `could not auto resolve a provider`.
</Warning>

### Show Bifrost deployments in the model picker

To make a Bifrost deployment appear in `/model`, copy a complete, compatible model entry from `~/.codex/models_cache.json` into a local catalog such as `~/.codex/bifrost_catalog.json`, then change its `slug` to the provider-qualified deployment name—for example, `bedrock/gpt-5.5`. Reference that catalog from the user-level `~/.codex/config.toml`:

```toml theme={null}
model_catalog_json = "/Users/<you>/.codex/bifrost_catalog.json"
```

Restart Codex after saving both files. The catalog schema and capability metadata are Codex-version-specific, so preserve the copied entry's remaining fields. For the complete entry shape and field-by-field guidance, see [Listing non-OpenAI models in the model picker](/cli-agents/codex-cli#listing-non-openai-models-in-the-model-picker).

## Switching models

Switch explicitly to another configured deployment:

```text theme={null}
/model bedrock/gpt-5.4
```

If the installed Codex version opens the picker instead of accepting the argument, restart with:

```bash theme={null}
codex --model bedrock/gpt-5.4
```

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
