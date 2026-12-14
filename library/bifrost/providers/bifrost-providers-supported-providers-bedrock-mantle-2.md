---
title: "AWS Bedrock Mantle: 2. SigV4 — Inherited AWS Credentials / IAM Role"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock-mantle.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock Mantle: 2. SigV4 — Inherited AWS Credentials / IAM Role."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-mantle.md
---

# AWS Bedrock Mantle

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock-mantle.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock Mantle: 2. SigV4 — Inherited AWS Credentials / IAM Role.

## 2. SigV4 — Inherited AWS Credentials / IAM Role

Leave access_key and secret_key empty and Bifrost inherits credentials from the AWS SDK default chain — IRSA (IAM Roles for Service Accounts), EC2 instance profile, or AWS_* environment variables. Only region is required.

```json config.json theme={null}
{
  "providers": {
    "bedrock_mantle": {
      "keys": [
        {
          "name": "mantle-iam",
          "value": "",
          "models": ["*"],
          "weight": 1.0,
          "bedrock_mantle_key_config": {
            "region": "us-east-1"
          }
        }
      ]
    }
  }
}
```

To assume an IAM role before requests (works with both explicit and inherited credentials), add role_arn (and optionally external_id / session_name):

```json config.json theme={null}
{
  "bedrock_mantle_key_config": {
    "region": "us-west-2",
    "role_arn": "env.AWS_ROLE_ARN",
    "external_id": "env.AWS_EXTERNAL_ID",
    "session_name": "bifrost-session"
  }
}
```

## 3. API Key (Bearer)

Alternatively, authenticate with a Bedrock Mantle API key sent as a Bearer token. Set the top-level key value and leave the SigV4 credentials empty (region is still required):

```json config.json theme={null}
{
  "providers": {
    "bedrock_mantle": {
      "keys": [
        {
          "name": "mantle-api-key",
          "value": "env.BEDROCK_MANTLE_API_KEY",
          "models": ["*"],
          "weight": 1.0,
          "bedrock_mantle_key_config": {
            "region": "us-east-1"
          }
        }
      ]
    }
  }
}
```

## Usage

Address models with the bedrock_mantle/ prefix:

```bash cURL theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bedrock_mantle/anthropic.claude-opus-4-8",
    "messages": [{ "role": "user", "content": "Hello!" }]
  }'
```

Both surfaces are addressed identically — bedrock_mantle/anthropic.claude-opus-4-8 (native Anthropic) and bedrock_mantle/openai.gpt-oss-120b (OpenAI-compatible) — Bifrost routes each to the right API.
