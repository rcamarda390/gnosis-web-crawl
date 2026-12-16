---
title: "Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 8)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 8)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-5.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-7.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 8).

## OAuth-minted keys (oauth_key_config) (cont. 8)

> [tab] AWS Bedrock Mantle
>
> ### AWS Bedrock Mantle
>
> Bedrock Mantle requires bedrock_mantle_key_config with a required region (no default). It authenticates with AWS SigV4 or an optional Bearer API key. See the [Bedrock Mantle provider page](by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-mantle.md) for model-ID details.
>
> > [tab] Static Credentials
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "bedrock_mantle": {
> >       "keys": [
> >         {
> >           "name": "mantle-static",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "bedrock_mantle_key_config": {
> >             "region": "us-east-1",
> >             "access_key": "env.AWS_ACCESS_KEY_ID",
> >             "secret_key": "env.AWS_SECRET_ACCESS_KEY",
> >             "session_token": "env.AWS_SESSION_TOKEN"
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
> > When only region is set, Bifrost inherits credentials from the AWS SDK default chain - IRSA, EC2 instance profile, or AWS_* env vars.
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "bedrock_mantle": {
> >       "keys": [
> >         {
> >           "name": "mantle-iam",
> >           "value": "",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "bedrock_mantle_key_config": {
> >             "region": "us-east-1"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
> >
> > To assume an IAM role before requests (works with both inherited and explicit credentials), add role_arn (and optionally external_id / session_name):
> >
> > ```json theme={null}
> > {
> >   "bedrock_mantle_key_config": {
> >     "region": "us-west-2",
> >     "role_arn": "env.AWS_ROLE_ARN",
> >     "external_id": "env.AWS_EXTERNAL_ID",
> >     "session_name": "bifrost-session"
> >   }
> > }
> > ```
>
> > [tab] API Key (Bearer)
> >

## OAuth-minted keys (oauth_key_config) (cont. 9)

> > Set the top-level value to a Bedrock Mantle API key and leave the SigV4 credentials empty (region is still required).
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "bedrock_mantle": {
> >       "keys": [
> >         {
> >           "name": "mantle-api-key",
> >           "value": "env.BEDROCK_MANTLE_API_KEY",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "bedrock_mantle_key_config": {
> >             "region": "us-east-1"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
