---
title: "Provider Setup: Provider Setup (continued 12)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: Provider Setup (continued 12)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-6.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-8.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: Provider Setup (continued 12).

## Provider Setup (continued 12)

> [tab] Groq / Mistral / Gemini / Others
>
> ### Standard API-Key Providers
>
> These providers follow the same simple pattern - one or more keys with weights.
>
> > [tab] Groq
> >
> > ```bash theme={null}
> > kubectl create secret generic groq-credentials \
> >   --from-literal=api-key='gsk_your_groq_api_key'
> > ```
> >
> > ```yaml theme={null}
> > bifrost:
> >   providers:
> >     groq:
> >       keys:
> >         - name: "groq-primary"
> >           value: "env.GROQ_API_KEY"
> >           weight: 1
> >           models: ["*"]
> >
> >   providerSecrets:
> >     groq-key:
> >       existingSecret: "groq-credentials"
> >       key: "api-key"
> >       envVar: "GROQ_API_KEY"
> > ```
>
> > [tab] Gemini
> >
> > ```bash theme={null}
> > kubectl create secret generic gemini-credentials \
> >   --from-literal=api-key='your-gemini-api-key'
> > ```
> >
> > ```yaml theme={null}
> > bifrost:
> >   providers:
> >     gemini:
> >       keys:
> >         - name: "gemini-main"
> >           value: "env.GEMINI_API_KEY"
> >           weight: 1
> >           models: ["*"]
> >
> >   providerSecrets:
> >     gemini-key:
> >       existingSecret: "gemini-credentials"
> >       key: "api-key"
> >       envVar: "GEMINI_API_KEY"
> > ```
>
> > [tab] Mistral
> >
> > ```bash theme={null}
> > kubectl create secret generic mistral-credentials \
> >   --from-literal=api-key='your-mistral-api-key'
> > ```
> >
> > ```yaml theme={null}
> > bifrost:
> >   providers:
> >     mistral:
> >       keys:
> >         - name: "mistral-main"
> >           value: "env.MISTRAL_API_KEY"
> >           weight: 1
> >           models: ["*"]
> >
> >   providerSecrets:
> >     mistral-key:
> >       existingSecret: "mistral-credentials"
> >       key: "api-key"
> >       envVar: "MISTRAL_API_KEY"
> > ```
>
> > [tab] Cohere / Perplexity / xAI / Others
> >
> > All standard API-key providers follow the same pattern. Replace the provider name and env var name accordingly:
> >
> > ```yaml theme={null}
> > bifrost:

## Provider Setup (continued 13)

> >   providers:
> >     cohere:
> >       keys:
> >         - name: "cohere-main"
> >           value: "env.COHERE_API_KEY"
> >           weight: 1
> >     perplexity:
> >       keys:
> >         - name: "perplexity-main"
> >           value: "env.PERPLEXITY_API_KEY"
> >           weight: 1
> >     xai:
> >       keys:
> >         - name: "xai-main"
> >           value: "env.XAI_API_KEY"
> >           weight: 1
> >     cerebras:
> >       keys:
> >         - name: "cerebras-main"
> >           value: "env.CEREBRAS_API_KEY"
> >           weight: 1
> >     deepseek:
> >       keys:
> >         - name: "deepseek-main"
> >           value: "env.DEEPSEEK_API_KEY"
> >           weight: 1
> >     openrouter:
> >       keys:
> >         - name: "openrouter-main"
> >           value: "env.OPENROUTER_API_KEY"
> >           weight: 1
> >     nebius:
> >       keys:
> >         - name: "nebius-main"
> >           value: "env.NEBIUS_API_KEY"
> >           weight: 1
> > ```
>
> Install command (any of the above)
>
> ```bash theme={null}
> helm install bifrost bifrost/bifrost \
>   --set image.tag=v1.4.11 \
>   -f provider-values.yaml
> ```
