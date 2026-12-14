---
title: "AWS Bedrock: Private and Custom Endpoints (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Private and Custom Endpoints (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-5.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-7.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Private and Custom Endpoints (cont. 1).

## Private and Custom Endpoints (cont. 1)

> [!WARNING]
>
> Private endpoints need network_config.allow_private_network: true on the Bedrock provider. Bifrost checks every address a Bedrock host resolves to before connecting, the same check the other providers apply. Without the flag it refuses private addresses (10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16, IPv6 unique-local), and the request fails with connection to private IP <ip> is not allowed: set network_config.allow_private_network to true ....
>
> This applies whenever the host resolves to a private address, not only when you set an override: an interface VPC endpoint resolves to private IPs, and with private DNS enabled so does the default bedrock-runtime.<region>.amazonaws.com inside the VPC. Loopback is always allowed. Link-local and cloud metadata addresses (169.254.0.0/16, fe80::/10) are always refused, even with the flag. Connections to a proxy from proxy_config or HTTPS_PROXY are not checked; the proxy connects to Bedrock.

```json theme={null}
{
  "providers": {
    "bedrock": {
      "network_config": {
        "base_url": "https://bedrock-runtime.internal.example.com",
        "allow_private_network": true
      },
      "keys": [
        {
          "name": "bedrock-private",
          "models": ["*"],
          "weight": 1.0,
          "bedrock_key_config": {
            "region": "us-east-1",
            "endpoints": {
              "control_plane": "env.AWS_ENDPOINT_URL_BEDROCK"
            }
          }
        }
      ]
    }
  }
}
```

Bifrost does not read the AWS SDK's AWS_ENDPOINT_URL* environment variables. Reference them explicitly with the env. prefix as above.

## Beta Headers

For Claude models on Bedrock, Bifrost validates anthropic-beta headers and drops unsupported headers from the request.

Supported: computer-use-*, structured-outputs-*, compact-*, context-management-*, interleaved-thinking-*, context-1m-*

Not supported: advanced-tool-use-*, mcp-client-*, prompt-caching-scope-*, files-api-*, skills-*, fast-mode-*, redact-thinking-*

You can override these defaults per provider via the Beta Headers tab in provider configuration or via [beta_header_overrides](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-provider-configuration.md). See the full support matrix in the [Anthropic provider docs](by-subject/bifrost/providers/bifrost-providers-supported-providers-anthropic.md).

AWS bedrock Beta Headers configuration tab showing supported and unsupported Anthropic beta features with override options

## 1. Chat Completions

## Parameter Mapping

| Parameter | Transformation | Notes |
| - | - | - |
| max_completion_tokens | → inferenceConfig.maxTokens | Required field in Bedrock |
| temperature, top_p | Direct pass-through to inferenceConfig | |
| stop | → inferenceConfig.stopSequences | Array of strings |
| response_format | → outputConfig.textFormat, or a structured output tool (see Structured Output) | Native, or bf_so_* tool |
| tools | Schema restructured (see Tool Conversion) | |
| tool_choice | Type mapped (see Tool Conversion) | |
| parallel_tool_calls | false → additionalModelRequestFields.tool_choice.disable_parallel_tool_use | Anthropic models only |
| reasoning | Model-specific thinking config (see Reasoning / Thinking) | |
| user | → metadata.userID (if provided) | Bedrock-specific metadata |
| service_tier | → serviceModelTier (if provided) | Performance tier selection |
| top_k | Via extra_params (model-specific) | Bedrock-specific sampling |

## Dropped Parameters

The following parameters are silently ignored: frequency_penalty, presence_penalty, logit_bias, logprobs, top_logprobs, seed
