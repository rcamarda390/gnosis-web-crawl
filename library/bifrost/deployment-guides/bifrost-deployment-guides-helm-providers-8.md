---
title: "Provider Setup: Provider Setup (continued 14)"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/helm/providers.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Provider Setup: Provider Setup (continued 14)."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-7.md
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-providers-9.md
---

# Provider Setup

> Source: https://docs.getbifrost.ai/deployment-guides/helm/providers.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Provider Setup: Provider Setup (continued 14).

## Provider Setup (continued 14)

> [tab] Self-Hosted
>
> ### Self-Hosted Providers
>
> Self-hosted providers point to a URL you operate. No API key is typically required (value: "").
>
> > [tab] Ollama
> >
> > ```yaml theme={null}
> > # ollama-values.yaml
> > image:
> >   tag: "v1.4.11"
> >
> > bifrost:
> >   providers:
> >     ollama:
> >       keys:
> >         - name: "ollama-local"
> >           value: ""
> >           weight: 1
> >           models: ["*"]
> >           ollama_key_config:
> >             url: "http://ollama.default.svc.cluster.local:11434"
> > ```
> >
> > ```bash theme={null}
> > helm install bifrost bifrost/bifrost -f ollama-values.yaml
> > ```
> >
> > Using an env var for the URL (useful across environments):
> >
> > ```bash theme={null}
> > kubectl create secret generic ollama-config \
> >   --from-literal=url='http://ollama.default.svc.cluster.local:11434'
> > ```
> >
> > ```yaml theme={null}
> >           ollama_key_config:
> >             url: "env.OLLAMA_URL"
> >
> >   providerSecrets:
> >     ollama-url:
> >       existingSecret: "ollama-config"
> >       key: "url"
> >       envVar: "OLLAMA_URL"
> > ```
>
> > [tab] vLLM
> >
> > vLLM instances are model-specific - one key per served model.
> >
> > ```yaml theme={null}
> > # vllm-values.yaml
> > image:
> >   tag: "v1.4.11"
> >
> > bifrost:
> >   providers:
> >     vllm:
> >       keys:
> >         - name: "vllm-llama3-70b"
> >           value: ""
> >           weight: 1
> >           models: ["llama-3-70b"]
> >           vllm_key_config:
> >             url: "http://vllm.default.svc.cluster.local:8000"
> >             model_name: "meta-llama/Meta-Llama-3-70B-Instruct"
> >         - name: "vllm-mistral"
> >           value: ""
> >           weight: 1
> >           models: ["mistral-7b"]
> >           vllm_key_config:
> >             url: "http://vllm-mistral.default.svc.cluster.local:8000"
> >             model_name: "mistralai/Mistral-7B-Instruct-v0.3"
> > ```
> >
> > ```bash theme={null}

## Provider Setup (continued 15)

> > helm install bifrost bifrost/bifrost -f vllm-values.yaml
> > ```
>
> > [tab] SGLang
> >
> > ```yaml theme={null}
> > # sgl-values.yaml
> > image:
> >   tag: "v1.4.11"
> >
> > bifrost:
> >   providers:
> >     sgl:
> >       keys:
> >         - name: "sgl-main"
> >           value: ""
> >           weight: 1
> >           models: ["*"]
> >           sgl_key_config:
> >             url: "http://sgl-router.default.svc.cluster.local:30000"
> > ```
> >
> > ```bash theme={null}
> > helm install bifrost bifrost/bifrost -f sgl-values.yaml
> > ```
>
> > [tab] HuggingFace / Replicate
> >
> > These providers use aliases to map logical model names to provider-specific IDs.
> >
> > ```yaml theme={null}
> > bifrost:
> >   providers:
> >     huggingface:
> >       keys:
> >         - name: "hf-main"
> >           value: "env.HF_API_KEY"
> >           weight: 1
> >           models: ["llama-3", "mixtral"]
> >           aliases:
> >             llama-3: "meta-llama/Meta-Llama-3-8B-Instruct"
> >             mixtral: "mistralai/Mixtral-8x7B-Instruct-v0.1"
> >
> >     replicate:
> >       keys:
> >         - name: "replicate-main"
> >           value: "env.REPLICATE_API_KEY"
> >           weight: 1
> >           models: ["llama-3"]
> >           aliases:
> >             llama-3: "meta/meta-llama-3-70b-instruct"
> >           replicate_key_config:
> >             use_deployments_endpoint: false
> > ```
