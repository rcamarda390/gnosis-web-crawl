---
title: "Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 12)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 12)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-7.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-providers-9.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: OAuth-minted keys (oauth_key_config) (cont. 12).

## OAuth-minted keys (oauth_key_config) (cont. 12)

> [tab] Databricks
>
> ### Databricks
>
> Databricks keys carry a workspace URL and, optionally, an OAuth machine-to-machine service principal. Both Databricks inference surfaces are served by this one provider; api_format selects between them, and auto picks by model name.
>
> > [tab] Personal Access Token
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "databricks": {
> >       "keys": [
> >         {
> >           "name": "databricks-main",
> >           "value": "env.DATABRICKS_TOKEN",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "databricks_key_config": {
> >             "workspace_url": "env.DATABRICKS_WORKSPACE_URL",
> >             "api_format": "auto"
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
>
> > [tab] OAuth M2M (Service Principal)
> >
> > Leave value unset. Bifrost mints and refreshes tokens from the workspace OIDC endpoint. It requests all-apis unless you set scopes, which a secret created with scopes needs. See [OAuth scopes](by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md).
> >
> > ```json theme={null}
> > {
> >   "providers": {
> >     "databricks": {
> >       "keys": [
> >         {
> >           "name": "databricks-service-principal",
> >           "models": ["*"],
> >           "weight": 1.0,
> >           "databricks_key_config": {
> >             "workspace_url": "env.DATABRICKS_WORKSPACE_URL",
> >             "api_format": "model_serving",
> >             "client_id": "env.DATABRICKS_CLIENT_ID",
> >             "client_secret": "env.DATABRICKS_CLIENT_SECRET",
> >             "forward_gateway_tags": true
> >           }
> >         }
> >       ]
> >     }
> >   }
> > }
> > ```
>
> See [Databricks](by-subject/bifrost/providers/bifrost-providers-supported-providers-databricks.md) for the full field reference.

## OAuth-minted keys (oauth_key_config) (cont. 13)

> [tab] Groq / Gemini / Mistral / Others
>
> ### Standard API-Key Providers
>
> These providers follow the same simple pattern - one or more keys with weights. Replace the provider name and env var name accordingly.
>
> ```json theme={null}
> {
>   "providers": {
>     "groq": {
>       "keys": [
>         {
>           "name": "groq-primary",
>           "value": "env.GROQ_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ]
>     },
>     "gemini": {
>       "keys": [
>         {
>           "name": "gemini-primary",
>           "value": "env.GEMINI_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ]
>     },
>     "mistral": {
>       "keys": [
>         {
>           "name": "mistral-primary",
>           "value": "env.MISTRAL_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ]
>     },
>     "cohere": {
>       "keys": [{ "name": "cohere-main", "value": "env.COHERE_API_KEY", "models": ["*"], "weight": 1.0 }]
>     },
>     "perplexity": {
>       "keys": [{ "name": "perplexity-main", "value": "env.PERPLEXITY_API_KEY", "models": ["*"], "weight": 1.0 }]
>     },
>     "xai": {
>       "keys": [{ "name": "xai-main", "value": "env.XAI_API_KEY", "models": ["*"], "weight": 1.0 }]
>     },
>     "cerebras": {
>       "keys": [{ "name": "cerebras-main", "value": "env.CEREBRAS_API_KEY", "models": ["*"], "weight": 1.0 }]
>     },
>     "deepseek": {
>       "keys": [{ "name": "deepseek-main", "value": "env.DEEPSEEK_API_KEY", "models": ["*"], "weight": 1.0 }]
>     },
>     "openrouter": {
>       "keys": [{ "name": "openrouter-main", "value": "env.OPENROUTER_API_KEY", "models": ["*"], "weight": 1.0 }]
>     },
>     "nebius": {
>       "keys": [{ "name": "nebius-main", "value": "env.NEBIUS_API_KEY", "models": ["*"], "weight": 1.0 }]
>     }
>   }
> }
> ```
