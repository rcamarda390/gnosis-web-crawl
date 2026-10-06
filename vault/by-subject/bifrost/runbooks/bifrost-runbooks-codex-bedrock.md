---
title: "Set up Codex CLI with Amazon Bedrock"
category: runbooks
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/runbooks/codex-bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Set up Codex CLI with Amazon Bedrock."
relates_to: ["bifrost-runbooks-codex-bedrock-2"]
---

# Set up Codex CLI with Amazon Bedrock

> Source: https://docs.getbifrost.ai/runbooks/codex-bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Set up Codex CLI with Amazon Bedrock.

> Configure Bedrock-hosted GPT deployments in Bifrost and connect Codex CLI end to end.

This runbook connects Codex CLI to GPT models on Amazon Bedrock through Bifrost. The current Bedrock-hosted GPT models expose the Responses API through **Bedrock**, so this setup uses Bifrost's `bedrock` provider.

```text theme={null}
Codex model: bedrock/gpt-5.5
  -> Bifrost deployment: gpt-5.5
    -> Bedrock model ID: openai.gpt-5.5
```

<Note>
  Codex custom providers can technically send other model families through a compatible Responses endpoint. This runbook deliberately uses GPT models because they are the natural fit for Codex and Bedrock exposes their Responses API directly.
</Note>

## Choose the model mappings

In this guide, a **deployment name** is the stable alias that you configure on a Bifrost provider key. Codex sends that name to Bifrost; Bifrost replaces it with the corresponding Bedrock model ID before inference.

| GPT model | Bedrock model ID | Recommended Bifrost deployment name |
| - | - | - |
| GPT-5.6 Sol | `openai.gpt-5.6-sol` | `gpt-5.6-sol` |
| GPT-5.6 Terra | `openai.gpt-5.6-terra` | `gpt-5.6-terra` |
| GPT-5.6 Luna | `openai.gpt-5.6-luna` | `gpt-5.6-luna` |
| GPT-5.5 | `openai.gpt-5.5` | `gpt-5.5` |
| GPT-5.4 | `openai.gpt-5.4` | `gpt-5.4` |

Sources: [GPT-5.6 Sol](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-56-sol.html), [GPT-5.6 Terra](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-56-terra.html), [GPT-5.6 Luna](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-56-luna.html), [GPT-5.5](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-55.html), and [GPT-5.4](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-54.html).

The recommended deployment names are Bifrost deployment mappings, not AWS-defined identifiers. You may choose another name, but the value selected in Codex must match the Bifrost deployment name exactly and should retain the `bedrock/` provider prefix.

## 1. Configure the Bedrock provider in Bifrost

In Bifrost, go to **Models > Model Providers > AWS Bedrock**, then add or edit the provider key that Codex will use.

<Frame caption="Map each Bifrost deployment name to its Bedrock model ID. Add only the models that you intend to expose to Codex.">
  <img src="https://mintcdn.com/bifrost/BVvl3c9DeClSoUDy/media/ui-bedrock-deployment-mappings.png?fit=max&auto=format&n=BVvl3c9DeClSoUDy&q=85&s=ba572ffb70e3c208e1cd27bb2957233d" alt="Bifrost Deployments table showing deployment names mapped to provider model IDs" width="1280" height="1188" data-path="media/ui-bedrock-deployment-mappings.png" />
</Frame>

<Warning>
  Deployment mappings do not automatically expand a restricted provider key's model allowlist. If `models` is not `*`, include every deployment name in `models` exactly as it appears in `deployments`.
</Warning>

See [AWS Bedrock](/providers/supported-providers/bedrock) for provider behavior.

## 2. Configure the virtual key

Create or edit the virtual key used by Codex:

1. Allow the `bedrock` provider.
2. Confirm the virtual key is active and has sufficient budget and rate limits.
