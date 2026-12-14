---
title: "Multimodal Support: Provider support"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Provider support."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-4.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-6.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Provider support.

## Provider support

| Provider / model | Text | Image | Audio | Video | File | Batch (multiple entries) | Per-item params | Media sources |
| - | - | - | - | - | - | - | - | - |
| Gemini gemini-embedding-2-preview | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | inline, Files API URI |
| Gemini gemini-embedding-001 | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ | — |
| Vertex gemini-embedding-2-preview | ✅ | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | inline, gs://, https:// |
| Vertex multimodalembedding@001 | ✅ | ✅ (max 1) | ❌ | ✅ (max 1) | ❌ | ❌ | ❌ | inline, gs:// |
| Vertex text-embedding-005 and other text models | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | — |
| Cohere embed-v4.0 | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | inline |
| Cohere embed-*-v3.0 | ✅ | ✅ (image-only entries) | ❌ | ❌ | ❌ | ✅ | ❌ | inline |
| Bedrock amazon.titan-embed-image-v1 | ✅ | ✅ (max 1) | ❌ | ❌ | ❌ | ❌ | ❌ | inline |
| Bedrock amazon.titan-embed-text-v1 / v2:0 | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | — |
| Bedrock cohere.embed-* | ✅ | ✅ | ❌ | ❌ | ❌ | ✅ | ❌ | inline |
| Bedrock amazon.nova-2-multimodal-embeddings-v1:0 | ✅ | ✅ | ✅ | ✅ | ❌ | ❌ | ❌ | inline, s3:// |
| OpenAI, Azure, Mistral, Parasail and other OpenAI-compatible | ✅ (+ tokens) | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | — |
| HuggingFace | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ❌ | — |

A part the target model cannot carry returns 400 naming the modality. Bifrost never drops a part silently.

## Text Embedding (all providers)

The simplest form — pass a string or array of strings directly in input:

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "cohere/embed-v4.0",
    "input": ["a golden retriever playing fetch"],
    "input_type": "search_document"
  }'
```

## Gemini

gemini-embedding-2-preview accepts text, image, audio, video and file (PDF) parts, in any combination, in one entry. gemini-embedding-001 is text-only.

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini/gemini-embedding-2-preview",
    "input": [
      [
        { "type": "text",  "text": "transcript of the audio" },
        { "type": "audio", "audio": { "data": "data:audio/mpeg;base64,<base64-encoded-mp3>" } }
      ]
    ]
  }'
```

For PDFs, use the file part type:

```json theme={null}
"input": [
  [
    { "type": "file", "file": { "data": "data:application/pdf;base64,<base64-encoded-pdf>", "mime_type": "application/pdf" } }
  ]
]
```

How Gemini receives media:

* Inline data is sent as inlineData.
* A url is sent as fileData.fileUri. The Gemini API only resolves [Files API](https://ai.google.dev/gemini-api/docs/files) URIs (https://generativelanguage.googleapis.com/v1beta/files/...) there, so upload large media first or send it inline. gs:// URIs are rejected with 400 on the Gemini provider; use Vertex for Cloud Storage media.
* Multiple entries are sent as one :batchEmbedContents call, and task_type / title are applied to every entry. This is also the only provider that honours per-item params.
* documentOcr and audioTrackExtraction go under embedContentConfig, the only place Gemini accepts them:

```json theme={null}
{
  "model": "gemini/gemini-embedding-2-preview",
  "input": [[ { "type": "file", "file": { "data": "data:application/pdf;base64,<...>" } } ]],
  "embedContentConfig": { "documentOcr": true, "audioTrackExtraction": true }
}
```

Token usage comes from Gemini's usageMetadata.
