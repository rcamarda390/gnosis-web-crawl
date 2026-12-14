---
title: "Azure: Microsoft-Decision-1 (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: Microsoft-Decision-1 (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-11.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-13.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: Microsoft-Decision-1 (cont. 1).

## Microsoft-Decision-1 (cont. 1)

A decision is priced from the model catalog: at the model's decision rates where it lists them, otherwise at its chat rates. A model the catalog does not list is priced at \$0; add a [pricing override](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md) for the Decisions request type to bill it.

## 11. Azure AI Speech

use_speech_endpoints sends speech and transcription requests to [Azure AI Speech](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/) instead of an Azure OpenAI deployment, on the same key and endpoint. Set it in azure_key_config to route every audio request on the key, or on an alias to route one model. An alias value wins over the key's in both directions. Other requests on the key, such as chat, still go to Azure OpenAI.

The endpoint must be a Foundry (AI Services) resource or a Speech resource with a custom domain. Both *.openai.azure.com and *.cognitiveservices.azure.com work.

An API key is sent as Ocp-Apim-Subscription-Key. Entra ID and managed identity send a bearer token, as for every other Azure call. A key with an explicit models list must list the alias names it serves.

```json theme={null}
{
  "name": "azure-key",
  "value": "env.AZURE_API_KEY",
  "models": ["*"],
  "azure_key_config": { "endpoint": "env.AZURE_ENDPOINT" },
  "aliases": {
    "mai-voice": { "model_id": "MAI-Voice-2.1-Flash", "use_speech_endpoints": true },
    "fast-stt": { "model_id": "fast-transcription", "use_speech_endpoints": true }
  }
}
```

The model ID, which is the alias model_id or the requested model on a key with use_speech_endpoints, picks the voice or transcription mode.

## Text to speech

Endpoint: POST /v1/audio/speech, sent to {endpoint}/tts/cognitiveservices/v1 as SSML

| Model ID | Voice sent to Azure |
| - | - |
| neural | voice as is, such as en-US-JennyNeural |
| A voice suffix, such as DragonHDLatestNeural or MAI-Voice-2.1-Flash | {voice}:{suffix}, such as en-US-Harper:MAI-Voice-2.1-Flash |

A voice that already contains : is sent as is. OpenAI voice names such as alloy are not Azure voices and get a 400.

| Parameter | Azure SSML |
| - | - |
| input | Escaped voice text. An input that starts with <speak is sent as the whole SSML document. |
| speed | <prosody rate="{speed}"> |
| language_code | xml:lang on <speak>, en-US when not set |
| style, styledegree, role | <mstts:express-as> |
| response_format | mp3 (default), opus, wav and pcm map to 24 kHz formats; aac and flac fall back to mp3; any other value is sent as the X-Microsoft-OutputFormat name |
| instructions | Dropped |

stream_format: "sse" streams the audio as Azure synthesizes it. usage.input_chars counts characters as Azure bills them: the whole SSML except the <speak> and <voice> tags, with each Chinese character counted twice. Markup Bifrost adds, such as <prosody>, is billed.

```bash theme={null}
curl http://localhost:8080/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "model": "azure/mai-voice",
    "voice": "en-US-Harper",
    "input": "Your order shipped.",
    "speed": 1.2
  }' --output speech.mp3
```
