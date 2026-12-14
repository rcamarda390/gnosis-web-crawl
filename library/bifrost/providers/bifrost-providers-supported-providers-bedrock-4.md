---
title: "AWS Bedrock: 2. Inherited AWS Credentials / IAM Role (cont. 2)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: 2. Inherited AWS Credentials / IAM Role (cont. 2)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-3.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-5.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: 2. Inherited AWS Credentials / IAM Role (cont. 2).

## 2. Inherited AWS Credentials / IAM Role (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "bedrock": {
>       "keys": [
>         {
>           "name": "bedrock-iam",
>           "models": ["*"],
>           "weight": 1.0,
>           "aliases": {
>             "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0"
>           },
>           "bedrock_key_config": {
>             "region": "us-east-1",
>             "role_arn": "env.AWS_ROLE_ARN",
>             "external_id": "env.AWS_EXTERNAL_ID",
>             "session_name": "bifrost-session"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
>
> > [!NOTE]
> >
> > Omit role_arn, external_id, and session_name for plain system identity
> > with no role assumption.

> [tab] Go SDK
>
> ```go theme={null}
> func (a *MyAccount) GetKeysForProvider(ctx *context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
>     switch provider {
>     case schemas.Bedrock:
>         return []schemas.Key{
>             {
>                 Models: []string{"*"},
>                 Weight: 1.0,
>                 Aliases: schemas.KeyAliases{
>                     "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0",
>                 },
>                 BedrockKeyConfig: &schemas.BedrockKeyConfig{
>                     // Leave AccessKey and SecretKey empty - resolved from IRSA/instance profile/env vars
>                     Region:          schemas.NewSecretVar("us-east-1"),
>                     RoleARN:         schemas.NewSecretVar("env.AWS_ROLE_ARN"),         // optional
>                     ExternalID:      schemas.NewSecretVar("env.AWS_EXTERNAL_ID"),      // optional
>                     RoleSessionName: schemas.NewSecretVar("bifrost-session"),          // optional
>                 },
>             },
>         }, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
> ```

## 3. API Key

Set value to a Bearer token for direct API key authentication. This method uses a Bearer token instead of SigV4 signing and does not support STS AssumeRole.

> [tab] Web UI
>
> AWS Bedrock API Key authentication setup in the Bifrost Web UI showing the API Key field and Region
>
> 1. Navigate to "Model Providers" → "Configurations" → "AWS Bedrock"
> 2. Click "Add Key" (or edit an existing key)
> 3. Under Authentication Method, select "API Key"
> 4. Set API Key: Your Bedrock API key (Bearer token)
> 5. Set Region: e.g., us-east-1
> 6. Configure Aliases if needed - see Inference Profiles & ARN Configuration when using inference profiles
> 7. Save

> [tab] API
>
> ```bash theme={null}
> # Step 1: Create the provider
> curl -X POST http://localhost:8080/api/providers \
>   -H "Content-Type: application/json" \
>   -d '{"provider": "bedrock"}'
>
> # Step 2: Create a key (API Key / Bearer token)
> curl -X POST http://localhost:8080/api/providers/bedrock/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "bedrock-api-key",
>     "value": "env.BEDROCK_API_KEY",
>     "models": ["*"],
>     "weight": 1.0,
>     "bedrock_key_config": {
>       "region": "us-east-1"
>     }
>   }'
> ```

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "bedrock": {
>       "keys": [
>         {
>           "name": "bedrock-api-key",
>           "value": "env.BEDROCK_API_KEY",
>           "models": ["*"],
>           "weight": 1.0,
>           "bedrock_key_config": {
>             "region": "us-east-1"
>           }
>         }
>       ]
>     }
>   }
> }
> ```
