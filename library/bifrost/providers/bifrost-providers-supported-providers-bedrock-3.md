---
title: "AWS Bedrock: 2. Inherited AWS Credentials / IAM Role"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: 2. Inherited AWS Credentials / IAM Role."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-4.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: 2. Inherited AWS Credentials / IAM Role.

## 2. Inherited AWS Credentials / IAM Role

Uses AWS's default credential chain when static credentials are not configured. That includes IAM roles (IRSA in EKS, ECS task role, EC2 instance profile), environment variables (AWS_ACCESS_KEY_ID/AWS_SECRET_ACCESS_KEY), and shared credential files.

> [tab] Web UI
>
> AWS Bedrock IAM Role authentication setup in the Bifrost Web UI showing optional Assume Role ARN, External ID, and Session Name fields
>
> 1. Navigate to "Model Providers" → "Configurations" → "AWS Bedrock"
> 2. Click "Add Key" (or edit an existing key)
> 3. Under Authentication Method, select "IAM Role (Inherited)"
> 4. Set Region: e.g., us-east-1
> 5. Configure Aliases if needed - see Inference Profiles & ARN Configuration when using inference profiles
> 6. *(Optional)* Set Assume Role ARN: to assume an IAM role before signing (e.g., arn:aws:iam::123456789012:role/BedrockRole)
> 7. *(Optional)* Set External ID: required when the role's trust policy demands it
> 8. *(Optional)* Set Session Name: identifies the session in CloudTrail (default: bifrost-session)
> 9. Save
>
> For system identity, leave steps 6–8 blank. Ensure your workload has an IAM role with Bedrock permissions attached (via IRSA, ECS task role, or EC2 instance profile), or that AWS_ACCESS_KEY_ID/AWS_SECRET_ACCESS_KEY are set in the environment.

## 2. Inherited AWS Credentials / IAM Role (cont. 1)

> [tab] API
>
> ```bash theme={null}
> # Step 1: Create the provider
> curl -X POST http://localhost:8080/api/providers \
>   -H "Content-Type: application/json" \
>   -d '{"provider": "bedrock"}'
>
> # Step 2a: System identity - leave credentials empty
> curl -X POST http://localhost:8080/api/providers/bedrock/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "bedrock-iam",
>     "models": ["*"],
>     "weight": 1.0,
>     "aliases": {
>       "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0"
>     },
>     "bedrock_key_config": {
>       "region": "us-east-1"
>     }
>   }'
>
> # Step 2b: AssumeRole - add role_arn on top
> curl -X POST http://localhost:8080/api/providers/bedrock/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "bedrock-assume-role",
>     "models": ["*"],
>     "weight": 1.0,
>     "bedrock_key_config": {
>       "region": "us-east-1",
>       "role_arn": "env.AWS_ROLE_ARN",
>       "external_id": "env.AWS_EXTERNAL_ID",
>       "session_name": "bifrost-session"
>     }
>   }'
> ```
>
> > [!NOTE]
> >
> > On v1.4.x, two differences apply: - Pass keys directly in the `POST
> >         /api/providers body - there is no separate /api/providers/{provider}/keys`
> > endpoint. - Replace the top-level aliases with "deployments" inside
> > bedrock_key_config.
