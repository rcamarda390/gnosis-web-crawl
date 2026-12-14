---
title: "Multimodal Support: Bedrock (cont. 1)"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Multimodal Support: Bedrock (cont. 1)."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-7.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-multimodal-9.md
---

# Multimodal Support

> Source: https://docs.getbifrost.ai/quickstart/gateway/multimodal.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Multimodal Support: Bedrock (cont. 1).

## Bedrock (cont. 1)

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bedrock/amazon.nova-2-multimodal-embeddings-v1:0",
    "input": [
      [ { "type": "image", "image": { "url": "s3://my-bucket/photos/cat.png" } } ]
    ],
    "task_type": "IMAGE_RETRIEVAL",
    "detailLevel": "STANDARD_IMAGE"
  }'
```

* Sources: inline data, or an s3://bucket/key URL that Nova reads directly. Any other URL returns 400.
* Format: Nova requires a declared format per media part and checks it against the bytes. Bifrost derives it from mime_type, or from the S3 key's extension, and returns 400 when it cannot. Supported: png, jpeg, webp, gif images; mp3, wav, ogg audio; mp4, mov, mkv, webm, flv, mpeg, wmv, 3gp video (sent to AWS as three_gp).
* task_type maps to embeddingPurpose: GENERIC_INDEX (default), GENERIC_RETRIEVAL, TEXT_RETRIEVAL, IMAGE_RETRIEVAL, VIDEO_RETRIEVAL, AUDIO_RETRIEVAL, DOCUMENT_RETRIEVAL, CLASSIFICATION, CLUSTERING.
* dimensions: 256, 384, 1024 or 3072 (default).
* Nova-specific top-level fields: truncationMode (END default, START, NONE), detailLevel (STANDARD_IMAGE default, DOCUMENT_IMAGE for text-heavy pages; image parts only), embeddingMode (video only, below).

Video returns one audio_video vector by default. Set embeddingMode to AUDIO_VIDEO_SEPARATE to get an audio vector and a video vector from one input:

```bash theme={null}
curl -X POST http://localhost:8080/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bedrock/amazon.nova-2-multimodal-embeddings-v1:0",
    "input": [
      [ { "type": "video", "video": { "url": "s3://my-bucket/clips/demo.mp4" } } ]
    ],
    "embeddingMode": "AUDIO_VIDEO_SEPARATE"
  }'
```

```json theme={null}
{
  "data": [
    { "index": 0, "modality": "audio", "embedding": [ ... ] },
    { "index": 1, "modality": "video", "embedding": [ ... ] }
  ]
}
```

## Bedrock (cont. 2)

Nova and Cohere-on-Bedrock report token usage only in a response header, which Bifrost reads into usage.

The native /bedrock/model/{modelId}/invoke route accepts Titan (inputText + inputImage), Nova (SINGLE_EMBEDDING) and Cohere (texts / images / inputs) bodies and returns each family's own envelope.

## OpenAI-compatible providers

OpenAI, Azure OpenAI, Mistral, Parasail and every other provider that speaks the OpenAI embeddings dialect accept text and tokens parts only, and the two cannot be mixed in one request. Only encoding_format and dimensions are sent on the wire; task_type, title and auto_truncate are not part of the OpenAI format and are not forwarded.
