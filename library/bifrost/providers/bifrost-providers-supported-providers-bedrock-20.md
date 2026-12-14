---
title: "AWS Bedrock: Authentication Methods"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Authentication Methods."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-19.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-21.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Authentication Methods.

## Authentication Methods

### 1. Explicit Credentials

Provide access_key and secret_key directly in bedrock_key_config. Optionally include a session_token for pre-obtained temporary credentials.

```json theme={null}
{
  "bedrock_key_config": {
    "access_key": "your-aws-access-key",
    "secret_key": "your-aws-secret-key",
    "session_token": "optional-session-token",
    "region": "us-east-1"
  }
}
```

### 2. Default Credential Chain (IAM Role / Instance Profile)

Leave access_key and secret_key empty (or omit them). Bifrost calls AWS LoadDefaultConfig which automatically resolves credentials from the environment in this order:

* Environment variables (AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, AWS_SESSION_TOKEN)
* EKS IRSA (AWS_WEB_IDENTITY_TOKEN_FILE + AWS_ROLE_ARN)
* ECS task role
* EC2 instance profile (IMDS)
* ~/.aws/credentials default profile

```json theme={null}
{
  "bedrock_key_config": {
    "region": "us-east-1"
  }
}
```

### 3. STS AssumeRole

Set role_arn to assume an IAM role before signing requests. AssumeRole requires a valid source identity - it works when credentials are available either via explicit access_key/secret_key in key config, or via the default credential chain (environment variables, EC2 instance profile, ECS task role, EKS IRSA, etc.). If no credentials are available from either source, AssumeRole will fail.

```json theme={null}
{
  "bedrock_key_config": {
    "role_arn": "arn:aws:iam::123456789012:role/BedrockRole",
    "external_id": "optional-external-id",
    "session_name": "my-session",
    "region": "us-east-1"
  }
}
```

| Field | Required | Default | Notes |
| - | - | - | - |
| role_arn | Yes (for STS) | - | IAM role ARN to assume |
| external_id | No | - | Required when the role's trust policy demands it |
| session_name | No | bifrost-session | Identifies the session in CloudTrail logs |

## Inference Profiles & ARN Configuration

Bedrock inference profiles come in two forms, and Bifrost builds the request path differently for each:

| What you have | aliases value (model ID) | ARN field |
| - | - | - |
| Cross-region (system-defined) inference profile | us.anthropic.claude-3-5-sonnet-20241022-v2:0 | Optional - arn:aws:bedrock:{region}:{account}:inference-profile |
| Application inference profile | The profile's resource ID, e.g. abc12xyz | Required - arn:aws:bedrock:{region}:{account}:application-inference-profile |

When an ARN is set, Bifrost builds the runtime path as {arn}/{model_id}, URL-encodes it, and appends the operation - bedrock-runtime.{region}.amazonaws.com/model/{arn}%2F{model_id}/converse. When no ARN is set, the path is just {model_id} - enough for a plain model ID or a cross-region profile ID, which Bedrock resolves on its own. An application inference profile's resource ID carries no such context, so it only resolves when paired with the ARN prefix.

The prefix must match the resource type of the ID it is paired with - an inference-profile prefix paired with an application profile's resource ID does not resolve, and neither does an application-inference-profile prefix paired with a us.-prefixed profile ID.

## Where to put the ARN: key level vs deployment level

| Level | Field | Applies to |
| - | - | - |
| Key | bedrock_key_config.arn (Web UI: ARN (Optional) on the key form) | Every model served by that key |
| Deployment / alias | inference_profile_arn (Web UI: expand a deployment row → Bedrock overrides → Inference profile ARN) | That deployment only; overrides the key-level ARN |

Resolution order is deployment ARN → key ARN → none. A blank deployment ARN falls through to the key-level value.

Pick the level by what the key holds:

* Every model on the key is an application inference profile - set arn once at the key level and list only resource IDs in aliases. No per-deployment configuration needed.
* The key mixes profile types - some foundation models or cross-region profiles alongside application inference profiles - leave the key-level arn blank and set Inference profile ARN on only the deployments that need it. The rest keep sending the bare model ID.
