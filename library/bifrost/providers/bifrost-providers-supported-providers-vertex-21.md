---
title: "Vertex AI: Realtime"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/vertex.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Vertex AI: Realtime."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-vertex-20.md
---

# Vertex AI

> Source: https://docs.getbifrost.ai/providers/supported-providers/vertex.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Vertex AI: Realtime.

## Realtime

Gemini Live models such as gemini-3.8-live run on Vertex AI over a WebSocket. Bifrost serves them on two routes:

| Route | Protocol | Use it for |
| - | - | - |
| /v1/realtime?model=vertex/gemini-3.8-live | OpenAI Realtime | Apps written for the OpenAI Realtime API. Bifrost translates the events to Live and back, the same translation it does for Gemini Live on the Gemini API |
| /genai/ws/google.cloud.aiplatform.v1beta1.LlmBidiService/BidiGenerateContent | Google Live | Clients that already speak Live to Vertex AI, such as the Google GenAI SDK in Vertex mode. Frames are relayed as they are |

Authenticate with your Bifrost virtual key, as on any other route. After the first message, a session.update can still change output_modalities (or modalities) and audio.input.format on any Live model, and instructions, tools and tool_choice on Gemini 3 and later. The other settings are fixed when the session opens, so changes to them are ignored.

| Part | On Vertex AI |
| - | - |
| Endpoint | wss://{host}/ws/google.cloud.aiplatform.v1beta1.LlmBidiService/BidiGenerateContent. The host follows the key's region: us and eu use aiplatform.{region}.rep.googleapis.com, global uses aiplatform.googleapis.com, and any other region uses {region}-aiplatform.googleapis.com |
| Authentication | An OAuth bearer token from the key's service account or workload identity credentials. A key that carries only an API key is refused for realtime |
| Model | The setup frame names the model as projects/{project}/locations/{region}/publishers/google/models/{model}. The project and region are the key's, or those of the model alias the connection resolved through |
| Usage | Vertex names the response token fields candidates* where the Gemini API names them response*. Bifrost reads both, so output, audio and thinking tokens are counted the same way on either |
