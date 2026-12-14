---
title: "Azure: Speech to text"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/azure.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Azure: Speech to text."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-12.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-azure-14.md
---

# Azure

> Source: https://docs.getbifrost.ai/providers/supported-providers/azure.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Azure: Speech to text.

## Speech to text

Endpoint: POST /v1/audio/transcriptions, sent to {endpoint}/speechtotext/transcriptions:transcribe?api-version=2025-10-15 as an audio part and a JSON definition

| Model ID | Azure mode |
| - | - |
| fast-transcription | Fast transcription |
| llm-speech | LLM Speech (enhancedMode.task) |
| Any other, such as MAI-Transcribe-2 | enhancedMode.model set to the model ID |

LLM Speech and MAI-Transcribe are available only in [some regions](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/regions?tabs=llmspeech); other regions answer 400 with Enhanced mode is currently not supported yet.

| Field | Azure definition |
| - | - |
| language | locales. fast-transcription needs a full locale such as en-US; a bare code such as en is dropped and Azure detects the language. |
| prompt | enhancedMode.prompt on llm-speech; dropped otherwise |
| target_language | llm-speech translates into it |
| response_format: "verbose_json" | modelOptions.timestamps: "word" on MAI-Transcribe |
| response_format: "diarized_json", diarization, max_speakers | diarization |
| channels, phrases | channels, phraseList.phrases. Pass a comma-separated value in a multipart form. |
| profanity_filter_mode, transcribe_style | profanityFilterMode, modelOptions.transcribeStyle |

The response carries text, duration, language, segments (speaker-labelled when diarized) and words. usage.seconds is the duration rounded up to the second, which is what Azure meters.

```bash theme={null}
curl http://localhost:8080/v1/audio/transcriptions \
  -F model=azure/fast-stt \
  -F file=@call.wav \
  -F language=en-US \
  -F diarization=true
```

Until the model catalog lists rates for these model IDs, Bifrost reports their cost as \$0 while Azure still bills the usage; add a [pricing override](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md) to track it.

## 12. Azure Voice Live

use_voice_live_endpoints sends realtime WebSocket sessions to [Azure Voice Live](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/voice-live) instead of Azure OpenAI, on the same key and endpoint. Set it in azure_key_config for every realtime session on the key, or on an alias for one model. An alias value wins over the key's in both directions. Other requests on the key still go to Azure OpenAI.

Endpoint: /v1/realtime (WebSocket), sent to {endpoint}/voice-live/realtime?api-version=2026-04-10&model={model ID} with the key's API key or Entra token. An alias api_version replaces the default version.

```json theme={null}
"aliases": {
  "gpt-realtime-vl": { "model_id": "gpt-realtime", "use_voice_live_endpoints": true }
}
```

The model ID is a Voice Live model such as gpt-realtime, gpt-4.1 or phi4-mm-realtime, which needs no deployment. Connect to ws://localhost:8080/v1/realtime?model=azure/gpt-realtime-vl. Events pass through as Voice Live sends them, including object voices such as {"name": "en-US-Ava:DragonHDLatestNeural", "type": "azure-standard"}, azure_semantic_vad, noise suppression, word timestamps, visemes and session.avatar.connect.

* WebRTC (/v1/realtime/calls) and client secrets (/v1/realtime/client_secrets) answer 400: Voice Live signals WebRTC over its own WebSocket and reports usage on the browser's data channel.
* A realtime intent answers 400.
* Turns are priced at the Azure OpenAI rates for the same model name until the model catalog lists Voice Live rates.
