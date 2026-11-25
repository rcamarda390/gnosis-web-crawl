---
title: "Set up Codex CLI with Amazon Bedrock: 3. Setup harness (cont. 1)"
category: runbooks
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/runbooks/codex-bedrock.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Set up Codex CLI with Amazon Bedrock: 3. Setup harness (cont. 1)."
relates_to:
  - by-subject/bifrost/runbooks/bifrost-runbooks-codex-bedrock.md
---

# Set up Codex CLI with Amazon Bedrock

> Source: https://docs.getbifrost.ai/runbooks/codex-bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up Codex CLI with Amazon Bedrock: 3. Setup harness (cont. 1).

## 3. Setup harness (cont. 1)

> [tab] Without Edge installed
>
> Install Codex using the [official Codex CLI guide](https://developers.openai.com/codex/cli/).
>
> Put the provider configuration in the user-level ~/.codex/config.toml:
>
> ```toml theme={null}
> model = "bedrock/gpt-5.5"
> model_provider = "bifrost_bedrock"
>
> [model_providers.bifrost_bedrock]
> name = "Bifrost - Amazon Bedrock"
> base_url = "https://gateway.example.com/openai/v1"
> env_key = "BIFROST_API_KEY"
> wire_api = "responses"
> supports_websockets = false
> ```
>
> Replace only the gateway host; keep /openai/v1 in the URL.
>
> > [!WARNING]
> >
> > Provider and authentication settings must be in the user-level configuration. Codex ignores model_provider and model_providers in project-local .codex/config.toml files. See the [Codex configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference#configtoml).
>
> Export the virtual key in the shell that starts Codex:
>
> ```bash theme={null}
> export BIFROST_API_KEY="your-bifrost-virtual-key"
> ```
>
> Setting supports_websockets = false keeps Codex on HTTPS Responses requests for this custom provider.
>
> The bifrost_bedrock provider ID is intentionally custom. openai, ollama, and lmstudio are reserved Codex provider IDs. See [Custom model providers](https://learn.chatgpt.com/docs/config-file/config-advanced#custom-model-providers).

## 4. Test Codex

With Edge, start Codex normally:

```bash theme={null}
codex
```

Without Edge, start Codex with the configured default, or select the model explicitly:

```bash theme={null}
codex --model bedrock/gpt-5.5
```

Inside Codex, run /status. Without Edge, confirm the provider is bifrost_bedrock and the model is bedrock/gpt-5.5. With Edge, no custom Bifrost provider appears in Codex; confirm that Edge is connected instead. Then send:

```text theme={null}
Reply with codex-bedrock-ok. Do not call any tools.
```

Open Logs in Bifrost and confirm the request used bedrock and resolved the expected deployment to its Bedrock model ID.

## Model listing and the Codex model picker

The behavior in this section applies when Codex is configured directly without Edge. Bifrost's model endpoint and Codex's interactive picker are separate behaviors:

* GET /openai/v1/models is the model list exposed by the Bifrost virtual key.
* The current Codex slash command is /model.
* Codex's /model picker is primarily populated from the Codex model catalog. A successful Bifrost model-list response does not guarantee that every Bifrost deployment will appear in the picker.
* Passing bedrock/gpt-5.5 explicitly is the deterministic setup even when the picker does not list it.

> [!WARNING]
>
> Do not select an unrelated bundled model while model_provider = "bifrost_bedrock" is active. Codex sends the selected model through the same Bifrost provider. If Bifrost cannot map that model, the request can fail with could not auto resolve a provider.

### Show Bifrost deployments in the model picker

To make a Bifrost deployment appear in /model, copy a complete, compatible model entry from ~/.codex/models_cache.json into a local catalog such as ~/.codex/bifrost_catalog.json, then change its slug to the provider-qualified deployment name—for example, bedrock/gpt-5.5. Reference that catalog from the user-level ~/.codex/config.toml:

```toml theme={null}
model_catalog_json = "/Users/<you>/.codex/bifrost_catalog.json"
```

Restart Codex after saving both files. The catalog schema and capability metadata are Codex-version-specific, so preserve the copied entry's remaining fields. For the complete entry shape and field-by-field guidance, see [Listing non-OpenAI models in the model picker](by-subject/bifrost/cli-agents/bifrost-cli-agents-codex-cli.md).

## Switching models

Switch explicitly to another configured deployment:

```text theme={null}
/model bedrock/gpt-5.4
```

If the installed Codex version opens the picker instead of accepting the argument, restart with:

```bash theme={null}
codex --model bedrock/gpt-5.4
```
