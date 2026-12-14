---
title: "Decisions: Images by Reference"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/gateway/decisions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Decisions: Images by Reference."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions-3.md
  - by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions-5.md
---

# Decisions

> Source: https://docs.getbifrost.ai/quickstart/gateway/decisions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Decisions: Images by Reference.

## Images by Reference

TypeSafe places an image wherever its ID is written: in the input, inside a question's instructions, or in choice, score, and predicate criteria. Send each image as an input_image part with an id and the file base64-encoded in data, and write the id where the image belongs. The format is read from the bytes. A single message with one input_text part plus such parts sends that text as TypeSafe's state, so structured data stays structured:

```json theme={null}
"input": [
  {
    "role": "user",
    "content": [
      { "type": "input_text", "text": { "camera": "r-cam" } },
      { "type": "input_image", "id": "r-cam", "data": "/9j/4AAQ..." },
      { "type": "input_image", "id": "r-thumb", "data": "iVBORw0..." }
    ]
  }
]
```

Here r-cam is the evidence, and r-thumb can define a choice option ({ "value": "thumbs_up", "description": "r-thumb" }) without becoming part of the evidence. Bifrost adds the header TypeSafe requires for images. Images sent by reference work only with TypeSafe and Databricks' System One models; other providers reject them, including vLLM and SGLang, which would otherwise ignore the image and answer without it. See [TypeSafe: Images and Box](by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md).

To send the files as they are instead of base64, use a multipart request: the JSON goes in a part named request, each image in its own file part, and the image part names its file part with name instead of carrying data:

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -F 'request={
    "model": "typesafe/jev-1.14.0",
    "input": [{"role": "user", "content": [
      {"type": "input_text", "text": {"camera": "r-cam"}},
      {"type": "input_image", "id": "r-cam", "name": "camera-photo"}
    ]}],
    "questions": [{"type": "box", "name": "hand", "instructions": "the hand in `camera`"}]
  };type=application/json' \
  -F 'camera-photo=@camera.jpg;type=image/jpeg'
```

## Images by Reference (cont. 1)

A name in a JSON request, a name with no matching file part, and a file part no image or file part names are each rejected with 400.

## Files

Send a PDF, an audio clip, or a video as an input_file part. Its mime_type is required and decides how the file is read. Its bytes come from one of three places:

| Field | Holds |
| - | - |
| data | The file, base64-encoded (plain base64, not a data URL) |
| url | An HTTPS URL, or a Gemini Files API URI, the model fetches it from |
| name | The name of a file part in a multipart request, as for images by reference above. Use it for large files, which then travel as raw bytes instead of base64 |

```json theme={null}
"input": [
  {
    "role": "user",
    "content": [
      { "type": "input_text", "text": "Return request #8821." },
      { "type": "input_file", "data": "JVBERi0xLjcK...", "mime_type": "application/pdf" },
      { "type": "input_file", "url": "https://example.com/voicemail.mp3", "mime_type": "audio/mpeg" },
      { "type": "input_file", "url": "https://example.com/unboxing.mp4", "mime_type": "video/mp4", "detail": "low" }
    ]
  }
]
```

* detail sets a video's resolution (low, high, or auto); audio and PDFs take none.
* Images are always sent as input_image. An input_file with an image/* type is rejected with 400.
* Only [Gemini](by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md) reads files. Every other provider rejects a file with a 400, so a fallback can serve the request.

```bash theme={null}
curl http://localhost:8080/v1/decisions \
  -F 'request={
    "model": "gemini/gemini-decision-1",
    "input": [{"role": "user", "content": [
      {"type": "input_file", "name": "clip", "mime_type": "video/mp4"}
    ]}],
    "questions": [{"type": "predicate", "name": "damaged", "instructions": "Does the video show a damaged box?"}]
  };type=application/json' \
  -F 'clip=@unboxing.mp4;type=video/mp4'
```
