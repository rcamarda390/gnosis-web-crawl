---
title: "AWS Bedrock: 3. API Key (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: 3. API Key (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-4.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-6.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: 3. API Key (cont. 1).

## 3. API Key (cont. 1)

> [tab] Go SDK
>
> ```go theme={null}
> func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
>     switch provider {
>     case schemas.Bedrock:
>         return []schemas.Key{
>             {
>                 Value:  *schemas.NewSecretVar("env.BEDROCK_API_KEY"),
>                 Models: []string{"*"},
>                 Weight: 1.0,
>                 BedrockKeyConfig: &schemas.BedrockKeyConfig{
>                     Region: schemas.NewSecretVar("us-east-1"),
>                 },
>             },
>         }, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
> ```

bedrock_key_config fields:

| Field | Required | Default | Description |
| - | - | - | - |
| region | Yes | - | AWS region (e.g., us-east-1) |
| access_key | No | - | AWS access key ID |
| secret_key | No | - | AWS secret access key |
| session_token | No | - | AWS session token (for temporary credentials) |
| arn | No | - | Default inference profile ARN prefix for every model on this key; overridable per deployment (see Inference Profiles) |
| role_arn | No | - | IAM role ARN for STS AssumeRole |
| external_id | No | - | External ID for AssumeRole (when required by trust policy) |
| session_name | No | bifrost-session | Session name for AssumeRole CloudTrail logs |

Key-level fields:

| Field | Required | Description |
| - | - | - |
| aliases | No | Map model names to inference profile IDs or Bedrock model IDs (v1.5.0-prerelease2+) |
| aliases.*.inference_profile_arn | No | Per-deployment ARN prefix; overrides bedrock_key_config.arn (see Inference Profiles) |
| models | Yes | Models this key can serve; use ["*"] to allow all |
| bedrock_key_config.endpoints | No | Per-service hosts to dial instead of the public regional endpoints (see Private and Custom Endpoints) |

## Private and Custom Endpoints

By default Bifrost dials the public regional hosts (bedrock-runtime.<region>.amazonaws.com and so on). For AWS PrivateLink, air-gapped networks, or an internal proxy, point Bifrost at your own hosts in either of two ways:

* network_config.base_url on the Bedrock provider sets the bedrock-runtime host for every key. All inference (Converse, InvokeModel, the OpenAI-compatible runtime surface, Nova Sonic realtime, and ApplyGuardrail passthrough) goes there.
* bedrock_key_config.endpoints on a key sets hosts per service: runtime, control_plane (model listing, batch jobs), mantle, agent_runtime (rerank, InvokeAgent, Retrieve), and s3 (batch files). Values accept the env. prefix.

For bedrock-runtime, a key's endpoints.runtime wins over network_config.base_url, which wins over the public host. Other services never use base_url, because a single URL cannot serve them all. Configure those through endpoints if they must stay private too.

Only the host (and port) of either value is used. Bifrost always connects over HTTPS and builds the path itself, so a scheme or path in the value is ignored. region is still required: it sets the SigV4 credential scope.
