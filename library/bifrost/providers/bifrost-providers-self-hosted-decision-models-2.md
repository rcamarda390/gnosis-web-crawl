---
title: "Self-Hosted Decision Models: 3. Send a decision"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/self-hosted-decision-models.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Self-Hosted Decision Models: 3. Send a decision."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md
  - by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models-3.md
---

# Self-Hosted Decision Models

> Source: https://docs.getbifrost.ai/providers/self-hosted-decision-models.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Self-Hosted Decision Models: 3. Send a decision.

## 3. Send a decision

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -H "x-bf-passthrough-extra-params: true" \
  -d '{
    "model": "laya/english",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
    ],
    "min_confidence": 0.8
  }'
```

* Choosing a checkpoint. english reads 512 tokens, multilingual 1,024, and typed-decisions 1,024; longer input is truncated (see usage.truncated). Any other name without a slash, such as auto, lets Laya's router pick by language. A name with a slash is a 422.
* Laya-only fields (min_confidence, lang, max_len, task) need the x-bf-passthrough-extra-params: true header on /v1/decisions. On /typesafe/v1/systemone they pass through without it.
* Extra response fields such as answer_confidence, abstention, and routing are listed under [Provider-Specific Fields](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md). A server started with LAYA_JEV_STRICT=1 leaves them out.
* Images are rejected with a 400 before the call, so a [fallback](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) can serve the request.

## 1. Run the server

Nimble ships as an SGLang deployment on Modal with its own server app. Follow Nimble's [serving guide](https://github.com/bespokelabsai/nimble/blob/main/docs/MODAL_SERVING.md) to deploy your own; the public demo URL it once offered has been answering 503 no upstreams available. Because the Modal app wraps SGLang with Nimble's own prompt format, add it as a custom TypeSafe provider as below. A plain sglang serve deployment of a decision checkpoint (Clef, Kev, PPLX-Decider) needs no custom provider: use the [SGLang provider](by-subject/bifrost/providers/bifrost-providers-supported-providers-sgl.md).

## 2. Add the provider

> [tab] Web UI
>
> Nimble custom provider on the TypeSafe base type, with List Models and Decisions on
>
> 1. Navigate to Models > Model Providers and click Add New Provider.
> 2. In Add Custom Provider, set Name (for example nimble) and Base Format to Typesafe.
> 3. Set Base URL to your deployment's URL.
> 4. Under Allowed Request Types, turn on Decisions and List Models.
> 5. Turn on Is Keyless?. For a private deployment, send its auth headers through Network > Extra Headers instead.
> 6. Save.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "nimble": {
>       "network_config": {
>         "base_url": "https://<your-nimble-deployment>.modal.run"
>       },
>       "custom_provider_config": {
>         "base_provider_type": "typesafe",
>         "is_key_less": true,
>         "allowed_requests": {
>           "list_models": true,
>           "decisions": true
>         }
>       }
>     }
>   }
> }
> ```
>
> Replace base_url with your own deployment's URL before use.

## 3. Send a decision

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "nimble/nimble-latest",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
    ]
  }'
```

* Limits. Choice and score questions take 2-26 options, a request takes at most 64 questions, and each question's prompt must fit in 8,192 tokens. Oversized prompts are rejected, not truncated.
* Question names matter. Nimble keeps names and option keys in its prompt, so renaming a question can change its answer.
* Cold starts. A Modal deployment scales to zero after 2 idle minutes and takes a few minutes to wake, returning 503 meanwhile. Under load it can return 529; retry.
* Images are rejected with a 400 before the call.
