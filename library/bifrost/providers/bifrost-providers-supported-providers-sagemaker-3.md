---
title: "AWS SageMaker: Setup & Configuration (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sagemaker.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS SageMaker: Setup & Configuration (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker-4.md
---

# AWS SageMaker

> Source: https://docs.getbifrost.ai/providers/supported-providers/sagemaker.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS SageMaker: Setup & Configuration (cont. 1).

## Setup & Configuration (cont. 1)

> [tab] config.json
>
> Inherited IAM role (IRSA, instance profile, environment):
>
> ```json theme={null}
> {
>   "providers": {
>     "sagemaker": {
>       "keys": [
>         {
>           "name": "sagemaker-iam",
>           "value": "",
>           "models": ["*"],
>           "weight": 1.0,
>           "sagemaker_key_config": {
>             "region": "us-east-1"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> Explicit credentials with AssumeRole:
>
> ```json theme={null}
> {
>   "providers": {
>     "sagemaker": {
>       "keys": [
>         {
>           "name": "sagemaker-static",
>           "value": "",
>           "models": ["my-qwen-endpoint"],
>           "weight": 1.0,
>           "sagemaker_key_config": {
>             "region": "us-west-2",
>             "access_key": "env.AWS_ACCESS_KEY_ID",
>             "secret_key": "env.AWS_SECRET_ACCESS_KEY",
>             "session_token": "env.AWS_SESSION_TOKEN",
>             "role_arn": "env.SAGEMAKER_ROLE_ARN",
>             "external_id": "env.SAGEMAKER_EXTERNAL_ID",
>             "session_name": "bifrost-sagemaker"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> Pre-minted bearer token:
>
> ```json theme={null}
> {
>   "providers": {
>     "sagemaker": {
>       "keys": [
>         {
>           "name": "sagemaker-token",
>           "value": "env.SAGEMAKER_API_KEY",
>           "models": ["my-qwen-endpoint"],
>           "weight": 1.0,
>           "sagemaker_key_config": {
>             "region": "us-east-1"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> | Field | Type | Required | Description |
> | - | - | - | - |
> | region | string | Yes | AWS region of the endpoints. A model id region prefix overrides it per request. |
> | access_key | string | No | AWS access key. Leave it and secret_key empty to use the default AWS credential chain. |
> | secret_key | string | No | AWS secret key. Set together with access_key. |

## Setup & Configuration (cont. 2)

> | session_token | string | No | Session token for temporary credentials. |
> | role_arn | string | No | IAM role to assume before minting tokens. |
> | external_id | string | No | External ID for AssumeRole. |
> | session_name | string | No | Role session name for AssumeRole. |
> | endpoints.runtime | string | No | Runtime host override (see VPC endpoints). |
>
> All fields accept the env. prefix.

## VPC, FIPS and dual-stack endpoints

By default Bifrost calls runtime.sagemaker.{region}.amazonaws.com (.amazonaws.com.cn for cn-* regions). To use an interface VPC endpoint, a FIPS host or a dual-stack host, set endpoints.runtime:

```json theme={null}
{
  "sagemaker_key_config": {
    "region": "us-east-1",
    "endpoints": {
      "runtime": "vpce-0abc123-x1y2z3.runtime.sagemaker.us-east-1.vpce.amazonaws.com"
    }
  }
}
```

region is still required with an override, because it sets the token's credential scope.

## Usage

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sagemaker/my-qwen-endpoint",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

Streaming, tools and other chat parameters are passed to the container unchanged, so what works depends on the engine and how it was launched (for example, vLLM needs a tool-call parser for tool calling).

The Responses API works the same way:

```bash theme={null}
curl -X POST http://localhost:8080/v1/responses \
  -H "Content-Type: application/json" \
  -d '{
    "model": "sagemaker/us-west-2/my-endpoint/my-component",
    "input": "Summarize SageMaker inference components in one sentence."
  }'
```
