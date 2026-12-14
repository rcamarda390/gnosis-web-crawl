---
title: "TypeSafe: Images and Box"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use TypeSafe: Images and Box."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe-2.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-typesafe-4.md
---

# TypeSafe

> Source: https://docs.getbifrost.ai/providers/supported-providers/typesafe.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use TypeSafe: Images and Box.

## Images and Box

TypeSafe reads images placed by reference. Each image is listed once with an ID, and the image is placed wherever that ID is written: in the input, in a question's instructions, or in choice, score, and noul criteria, as a whole value or inside a sentence. An image in the input is evidence every question judges; an image in a question is only that question's reference material, such as an example that defines a choice option. A box question answers where something is in an image, and needs Jev 1.14: send jev-preview or jev-1.14.0 until jev-latest resolves to 1.14.

Bifrost adds the TypeSafe-Danger-Zone-Images: true header that TypeSafe requires whenever a request carries images or a box question, so clients do not send it. It is listed in the provider's Beta Headers settings, supported by default; overriding it to unsupported, or setting network_config.beta_header_overrides to {"typesafe-danger-zone-images": false}, stops Bifrost from sending it, so TypeSafe rejects image and box requests.

## Images and Box (cont. 1)

> [tab] /v1/decisions
>
> An image sent by reference is an input_image part with an id and its file base64-encoded in data; Bifrost reads the format from the bytes, as TypeSafe does. A single message with one input_text part plus such parts is sent to TypeSafe as that text for the state, and the text may be a string, an object, or an array, so a structured state stays structured:
>
> ```bash theme={null}
> curl http://localhost:8080/v1/decisions \
>   -H "Content-Type: application/json" \
>   -d '{
>     "model": "typesafe/jev-preview",
>     "input": [{
>       "role": "user",
>       "content": [
>         { "type": "input_text", "text": { "camera": "r-cam" } },
>         { "type": "input_image", "id": "r-cam", "data": "/9j/4AAQ..." },
>         { "type": "input_image", "id": "r-thumb", "data": "iVBORw0..." }
>       ]
>     }],
>     "questions": [
>       {
>         "type": "choice",
>         "name": "gesture",
>         "instructions": "Which gesture is the hand in camera making?",
>         "choices": [
>           { "value": "thumbs_up", "description": "r-thumb" },
>           { "value": "none", "description": "No hand." }
>         ]
>       },
>       { "type": "box", "name": "hand", "instructions": "the hand in camera" }
>     ]
>   }'
> ```
>
> The same request can also be sent as multipart, with each image in its own file part named by the image part's name instead of data; see [Images by Reference](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md). TypeSafe receives {"state": {"camera": "r-cam"}, "assets": {"r-cam": {...}, "r-thumb": {...}}, ...}: the example image r-thumb appears only in the gesture criteria, never in the state. The box answer reads:
>
> ```json theme={null}
> { "type": "box", "name": "hand", "box": { "top": 0.25, "bottom": 0.82, "left": 0.44, "right": 0.84 }, "confidence": 0.92 }
> ```
