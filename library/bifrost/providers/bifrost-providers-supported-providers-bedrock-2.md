---
title: "AWS Bedrock: 1. Explicit Credentials (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: 1. Explicit Credentials (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-3.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: 1. Explicit Credentials (cont. 1).

## 1. Explicit Credentials (cont. 1)

> [tab] API
>
> ```bash theme={null}
> # Step 1: Create the provider
> curl -X POST http://localhost:8080/api/providers \
>   -H "Content-Type: application/json" \
>   -d '{"provider": "bedrock"}'
>
> # Step 2: Create a key (Explicit Credentials)
> curl -X POST http://localhost:8080/api/providers/bedrock/keys \
>   -H "Content-Type: application/json" \
>   -d '{
>     "name": "bedrock-key",
>     "models": ["*"],
>     "weight": 1.0,
>     "aliases": {
>       "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0"
>     },
>     "bedrock_key_config": {
>       "access_key": "env.AWS_ACCESS_KEY_ID",
>       "secret_key": "env.AWS_SECRET_ACCESS_KEY",
>       "session_token": "env.AWS_SESSION_TOKEN",
>       "region": "us-east-1"
>     }
>   }'
> ```
>
> > [!NOTE]
> >
> > On v1.4.x, two differences apply:
> >
> > * Pass keys directly in the POST /api/providers body - there is no separate /api/providers/{provider}/keys endpoint.
> > * Replace the top-level aliases with "deployments" inside bedrock_key_config:
> >
> > ```json theme={null}
> > "bedrock_key_config": {
> >   "access_key": "env.AWS_ACCESS_KEY_ID",
> >   "secret_key": "env.AWS_SECRET_ACCESS_KEY",
> >   "region": "us-east-1",
> >   "deployments": {
> >     "claude-3-5-sonnet": "arn:aws:bedrock:us-east-1::foundation-model/..."
> >   }
> > }
> > ```

## 1. Explicit Credentials (cont. 2)

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "bedrock": {
>       "keys": [
>         {
>           "name": "bedrock-key",
>           "models": ["*"],
>           "weight": 1.0,
>           "aliases": {
>             "claude-3-5-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0"
>           },
>           "bedrock_key_config": {
>             "access_key": "env.AWS_ACCESS_KEY_ID",
>             "secret_key": "env.AWS_SECRET_ACCESS_KEY",
>             "session_token": "env.AWS_SESSION_TOKEN",
>             "region": "us-east-1"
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
> > On v1.4.x, use deployments inside bedrock_key_config instead of the
> > top-level aliases field.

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
>                     AccessKey:    *schemas.NewSecretVar("env.AWS_ACCESS_KEY_ID"),
>                     SecretKey:    *schemas.NewSecretVar("env.AWS_SECRET_ACCESS_KEY"),
>                     SessionToken: schemas.NewSecretVar("env.AWS_SESSION_TOKEN"),
>                     Region:       schemas.NewSecretVar("us-east-1"),
>                 },
>             },
>         }, nil
>     }
>     return nil, fmt.Errorf("provider %s not supported", provider)
> }
> ```
