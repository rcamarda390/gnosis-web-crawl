---
title: "Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 6)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 6)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-4.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-6.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 6).

## OAuth-minted keys (oauth_key_config) (cont. 6)

> [tab] AWS Bedrock
>
> ### AWS Bedrock
>
> Bedrock requires bedrock_key_config with at minimum a region. Three auth modes:
>
> > [tab] Static Credentials
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "bedrock": {
> >       "keys": [
> >         {
> >           "name": "bedrock-static",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "bedrock_key_config": {
> >             "region": "us-east-1",
> >             "access_key": "env.AWS_ACCESS_KEY_ID",
> >             "secret_key": "env.AWS_SECRET_ACCESS_KEY"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
>
> > [tab] IAM Role (instance profile / IRSA)
> >
> > When only region is set, Bifrost inherits credentials from the AWS SDK default chain - IRSA (IAM Roles for Service Accounts), EC2 instance profile, or AWS_* env vars.
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "bedrock": {
> >       "keys": [
> >         {
> >           "name": "bedrock-iam",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "bedrock_key_config": {
> >             "region": "us-east-1"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
>
> > [tab] STS AssumeRole
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "bedrock": {
> >       "keys": [
> >         {
> >           "name": "bedrock-assumerole",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "bedrock_key_config": {
> >             "region": "us-west-2",
> >             "role_arn": "env.AWS_ROLE_ARN",
> >             "external_id": "env.AWS_EXTERNAL_ID",
> >             "session_name": "bifrost-session"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
>
> Model aliases (map logical names to Bedrock inference profile IDs):
>
> ```json theme={null}
> {
>   "bedrock_key_config": {
>     "region": "us-east-1"
>   },

## OAuth-minted keys (oauth_key_config) (cont. 7)

>   "aliases": {
>     "claude-sonnet": "us.anthropic.claude-3-5-sonnet-20241022-v2:0",
>     "claude-haiku":  "us.anthropic.claude-3-5-haiku-20241022-v1:0"
>   }
> }
> ```
>
> Batch API - S3 configuration:
>
> ```json theme={null}
> {
>   "bedrock_key_config": {
>     "region": "us-east-1",
>     "access_key": "env.AWS_ACCESS_KEY_ID",
>     "secret_key": "env.AWS_SECRET_ACCESS_KEY",
>     "batch_s3_config": {
>       "buckets": [
>         {
>           "bucket_name": "my-bedrock-batch-bucket",
>           "prefix": "batch/",
>           "is_default": true
>         }
>       ]
>     }
>   }
> }
> ```
