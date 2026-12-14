---
title: "AWS SageMaker: Authentication"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/sagemaker.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS SageMaker: Authentication."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-sagemaker-3.md
---

# AWS SageMaker

> Source: https://docs.getbifrost.ai/providers/supported-providers/sagemaker.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS SageMaker: Authentication.

## Authentication

Every SageMaker key needs a region. Credentials come from one of three places:

| Method | Key value | sagemaker_key_config | When to use |
| - | - | - | - |
| Inherited IAM role | empty | region only | IRSA, EC2 instance profiles, ECS task roles, AWS_* environment variables |
| Explicit credentials | empty | access_key, secret_key, optional session_token | Static or temporary IAM user credentials |
| Bearer token | sagemaker-api-key-... | region only | A token minted outside Bifrost |

Both credential methods can assume an IAM role first: add role_arn, and optionally external_id and session_name.

With AWS credentials, Bifrost mints a sagemaker-api-key-... bearer token locally (no AWS call), the same way sagemaker-core's generate_token does:

* Tokens are cached per credential set and region, so a warm request is a single cache lookup.
* A token lasts one hour, or less when temporary credentials expire sooner.
* If SageMaker rejects a cached token as expired (403), Bifrost drops it and mints a new one on the next request.

A bearer token in the key value is sent as-is and never cached. Such tokens expire within 12 hours, so you must rotate them yourself.

> [!NOTE]
>
> A bearer-token key works only for chat and Responses. Listing models skips it, and [passthrough](by-subject/bifrost/integrations/bifrost-integrations-passthrough.md) refuses it with a 400, because both need AWS credentials to sign the request.

### IAM permissions

The principal Bifrost runs as (or assumes) needs:

| Action | Used for |
| - | - |
| sagemaker:CallWithBearerToken | Calling the runtime with the minted bearer token |
| sagemaker:InvokeEndpoint | Chat and Responses requests, and /invocations passthrough |
| sagemaker:InvokeEndpointWithResponseStream | /invocations-response-stream passthrough |
| sagemaker:ListEndpoints | Listing models (optional) |
| sts:AssumeRole | Only when role_arn is set |

## Setup & Configuration

> [tab] Web UI
>
> 1. Go to Model Providers, select AWS SageMaker, and click + to add a key.
> 2. Under Allowed Models, list the endpoints this key may reach, or keep All Models.
> 3. Under Authentication Method, pick IAM Role (Inherited), Explicit Credentials, or Bearer Token.
> 4. For explicit credentials, enter the Access Key and Secret Key, and the Session Token if the credentials are temporary. For a bearer token, paste the sagemaker-api-key-... value or an env. reference.
> 5. Enter the Region of your endpoints (required).
> 6. Optionally fill in Assume Role ARN, External ID and Session Name, and a Runtime host under VPC Endpoints.
> 7. Click Save.
>
>    SageMaker API Key Configuration

> [tab] API
>
> ```bash theme={null}
> curl -X POST http://localhost:8080/api/providers/sagemaker/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "sagemaker-iam",
>     "value": "",
>     "models": ["my-qwen-endpoint", "my-endpoint/my-component"],
>     "weight": 1.0,
>     "sagemaker_key_config": {
>       "region": "us-east-1",
>       "role_arn": "env.SAGEMAKER_ROLE_ARN"
>     }
>   }'
> ```
>
> Partial key updates keep the stored sagemaker_key_config, and masked credential values sent back unchanged keep their stored values. Listing providers and keys redacts the credentials. The region stays visible unless it comes from an environment variable or vault.
