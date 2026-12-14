---
title: "Ollama: 6. Decisions"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/ollama.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Ollama: 6. Decisions."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-ollama.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-ollama-3.md
---

# Ollama

> Source: https://docs.getbifrost.ai/providers/supported-providers/ollama.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Ollama: 6. Decisions.

## 6. Decisions

Ollama can run System One decision models locally: nimble, tev1, clef, clef-flash, and laya, with or without a tag (tev1:0.8b). Pull the model in Ollama, then call [/v1/decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md). Each model needs a minimum Ollama server version: nimble and tev1 need 0.35 or later, clef and clef-flash need 0.35.1 or later, and laya needs 0.40.0 or later.

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "ollama/nimble",
    "input": "Customer message: I was double charged and nobody replied to my two emails.",
    "questions": [
      { "type": "predicate", "name": "is_frustrated", "instructions": "Is the customer frustrated?" }
    ],
    "keep_alive": "10m"
  }'
```

Bifrost calls Ollama's /v1/systemone, which uses TypeSafe's System One format, so questions are converted as on [TypeSafe](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md). Ollama-specific behavior:

* Images must be base64 data URLs. All images in the request go into one list that every question sees, so their position relative to the text is not kept. An https URL is passed through and returns Ollama's error.
* keep_alive sets how long the model stays loaded after the request: a duration such as "5m", or a number of seconds. 0 unloads it right away; a negative value keeps it loaded. It works without the passthrough header.
* No key needed for a local server. If the key has a value, it is sent as a bearer token.

A model that is not pulled, or cannot answer decisions, returns Ollama's own error. A [router](by-subject/bifrost/features/bifrost-features-routers.md) lists the System One models you have pulled.

## Unsupported Features

| Feature | Reason |
| - | - |
| Speech/TTS | Not offered by Ollama API |
| Transcription/STT | Not offered by Ollama API |
| Batch Operations | Not offered by Ollama API |
| File Management | Not offered by Ollama API |

> [!NOTE]
>
> Ollama follows the OpenAI API specification for request format and error handling. Authentication is optional and depends on deployment (no authentication required for local access, optional Bearer token for protected instances).
>
> Critical: BaseURL must be explicitly configured pointing to your Ollama instance (e.g., http://localhost:11434 for local, https://ollama.example.com for remote).
