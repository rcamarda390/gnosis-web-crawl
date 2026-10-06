---
title: "AWS Bedrock Guardrails"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/aws-bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock Guardrails."
relates_to: ["bifrost-integrations-guardrails-aws-bedrock-2"]
---

# AWS Bedrock Guardrails

> Source: https://docs.getbifrost.ai/integrations/guardrails/aws-bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock Guardrails.

> Integrate AWS Bedrock Guardrails with Bifrost for enterprise-grade content filtering, PII protection, prompt attack detection, and image content analysis.

Bifrost integrates with **Amazon Bedrock Guardrails** to provide enterprise-grade content filtering and safety features with deep AWS integration. This page covers the configuration and capabilities of the AWS Bedrock guardrail provider.

<img src="https://mintcdn.com/bifrost/ybRKIoKPYjpUizJp/media/guardrails/bedrock-guardrails-provider-details.png?fit=max&auto=format&n=ybRKIoKPYjpUizJp&q=85&s=d3f3e1bc7752501d74c0df6f5abd251e" alt="AWS Bedrock Guardrails configuration form" width="3502" height="2114" data-path="media/guardrails/bedrock-guardrails-provider-details.png" />

## Capabilities

* **Content Filters**: Hate speech, insults, sexual content, violence, misconduct
* **Denied Topics**: Block specific topics or categories
* **Word Filters**: Custom profanity and sensitive word blocking
* **PII Protection**: Detect and redact 50+ PII entity types
* **Contextual Grounding**: Verify responses against source documents
* **Prompt Attack Detection**: Identify injection and jailbreak attempts
* **Image Content Support**: Analyze images in addition to text (PNG, JPEG)

<Note>
  **Streaming output:** When this profile is used in an `output` or `both` rule, Bifrost accumulates the stream until the model response is complete, then checks the full response. It does not check individual stream chunks. See [Streaming Output Guardrails](/enterprise/guardrails#streaming-output-guardrails) for details.
</Note>

## Configuration Fields

| Field | Type | Required | Default | Description |
| - | - | - | - | - |
| `auth_type` | enum | No | inferred | `keys`, `api_key`, or `iam_role`. |
| `access_key` | string | Conditional | - | Required with `auth_type: keys`. |
| `secret_key` | string | Conditional | - | Required with `auth_type: keys`. |
| `session_token` | string | No | - | Optional AWS session token with static credentials. |
| `bedrock_api_key` | string | Conditional | - | Required with `auth_type: api_key`. |
| `role_arn` | string | No | - | IAM role ARN to assume after resolving the selected credential source. |
| `external_id` | string | No | - | Optional external ID for the assumed role. |
| `session_name` | string | No | - | Optional STS session name for the assumed role. |
| `guardrail_arn` | string | Yes | - | ARN of the Bedrock guardrail |
| `guardrail_version` | string | Yes | - | Version of the guardrail (e.g., "1", "DRAFT") |
| `region` | string | No when encoded in `guardrail_arn` | - | AWS region. Bifrost derives it from a full guardrail ARN when omitted. |
| `images_enabled` | boolean | No | `true` | Send PNG and JPEG image blocks to Bedrock Guardrails. |

## Authentication

Choose one of the following authentication modes.

### Static AWS credentials

```json theme={null}
{
  "access_key": "AKIAXXXXXXXXXXXXXXXXXX",
  "secret_key": "your-secret-access-key",
  "guardrail_arn": "arn:aws:bedrock:us-east-1:123456789:guardrail/abc123",
  "guardrail_version": "1",
  "region": "us-east-1"
}
```

### Bedrock API key

```json theme={null}
{
  "auth_type": "api_key",
  "bedrock_api_key": "your-bedrock-api-key",
  "guardrail_arn": "arn:aws:bedrock:us-east-1:123456789:guardrail/abc123",
  "guardrail_version": "1"
}
```

### IAM role or default credential chain

Set `auth_type` to `iam_role`. Bifrost uses the AWS SDK default credential chain (for example, IRSA, an EC2/ECS role, environment credentials, or a shared credentials file). Set `role_arn` to assume a different role when needed.
