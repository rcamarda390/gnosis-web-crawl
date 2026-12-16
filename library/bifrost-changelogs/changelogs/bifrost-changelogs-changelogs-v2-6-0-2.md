---
title: "v2.6.0: ✨ Features (cont. 1)"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.6.0.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.6.0: ✨ Features (cont. 1)."
relates_to:
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0.md
  - by-subject/bifrost-changelogs/changelogs/bifrost-changelogs-changelogs-v2-6-0-3.md
---

# v2.6.0

> Source: https://docs.getbifrost.ai/changelogs/v2.6.0.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.6.0: ✨ Features (cont. 1).

## ✨ Features (cont. 1)

* Warp Management Actions - Warp answers questions about the gateway's configuration and can create resources through the Bifrost MCP. Every write ends the turn with a confirmation card that shows the tool, its arguments and whether it is destructive, and runs only after the user confirms. Writes are off unless enabled in Warp settings. New endpoints shared with Warp: GET /api/session/me, user limit lookups, GET /api/logs/search (semantic search) and GET /api/logs/{id}/trace
* Claude Code Gateway Sign-In - Claude Code can sign in to Bifrost with /login (Cloud gateway) at <issuer_url>/gateway/claude-code: device-code sign-in through the OAuth consent page (virtual key, user or anonymous), silent token refresh, Messages inference resolved to the approved virtual key, managed settings, and optional forwarding of Claude Code's OTLP telemetry to your collectors, stamped with the signed-in virtual key, team, customer or user. The consent page requires the code shown in the terminal and can deny a sign-in, users with no access are refused, and enabling a gateway or changing its managed settings needs an admin session. Configured under oauth2_server_config.gateways.claude_code or on the new Settings → Gateways page, independent of the MCP auth mode
  > [!WARNING]
  >
  > The gateway reserves the /gateway route prefix. A server.base_path whose first segment is gateway is refused at startup, so move such a deployment to another prefix before upgrading.
* Realtime Speech and Live Sessions - /v1/realtime serves Gemini Live on the Gemini API and Vertex AI, ElevenLabs Scribe and Soniox real-time transcription (intent=transcription). GenAI SDK clients in Vertex mode can open Live sessions on /genai. A new WebSocket at /v1/audio/speech/stream streams text in and audio back while the text is still arriving, billed once per session and logged with the full spoken text

## ✨ Features (cont. 2)

* ElevenLabs Drop-In Routes - ElevenLabs SDKs and raw clients can point at {gateway}/elevenlabs and send a Bifrost virtual key in xi-api-key: text-to-speech (with and without timestamps), the model list filtered to the key's models, and the native Scribe and text-to-dialogue WebSockets, with governance, logging and cost tracking. /elevenlabs_passthrough forwards any other ElevenLabs route
* Vertex Text-to-Speech - Vertex serves /v1/audio/speech through Cloud Text-to-Speech (Chirp 3 HD and other Google voices) and through Gemini TTS models, including streaming for Gemini TTS
* Soniox Provider - New soniox provider for speech-to-text (async jobs behind /v1/audio/transcriptions), text-to-speech with streaming, and real-time transcription
* Baseten Provider - New baseten provider for Model APIs and dedicated deployments: chat, Responses, embeddings and transcription, /v1/decisions through System One, image generation on dedicated deployments (including the dashboard's /predict URL), and rerank on dedicated BEI deployments
* Kimchi Provider - New kimchi provider for chat, Responses, embeddings and list models (thanks [@arnasnn](https://github.com/arnasnn)!)
* MachGen Provider - New machgen provider for MachGen's image and video models: text-to-image, image edit, and async video generation with retrieve and download, settled and priced by the video job sweeper. /v1/models lists the models each key can use, with their task types. Set up from the UI or providers.machgen in config.json (thanks [@nishkarsh-machgen](https://github.com/nishkarsh-machgen)!)
* Sarvam Token Factory v2 - Sarvam chat and model listing move to Token Factory v2, and Sarvam Prism serves /v1/decisions (thanks [@vikashmaddi-sarvam](https://github.com/vikashmaddi-sarvam)!)
  > [!WARNING]
  >
  > sarvam-30b is no longer served. Use sarvam-105b.
