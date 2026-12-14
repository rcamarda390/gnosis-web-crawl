---
title: "Google Gemini: 12. Decisions (cont. 1)"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/gemini.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Google Gemini: 12. Decisions (cont. 1)."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini-9.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-gemini-11.md
---

# Google Gemini

> Source: https://docs.getbifrost.ai/providers/supported-providers/gemini.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Google Gemini: 12. Decisions (cont. 1).

## 12. Decisions (cont. 1)

* predicate, choice and score questions become Gemini's noul, choice and score, keyed by each question's name when it is a valid Gemini key (1 to 64 letters, digits, _ or -), and by question_1, question_2, ... (its position) otherwise, such as for an unnamed question or one named Is the sky blue?. Gemini's model never reads the keys, and each answer comes back under its question's own name. A predicate's criteria become true_description and false_description. Gemini reads question text only, so structured instructions and descriptions are sent as JSON text, and instructions written as parts are joined into text. box questions are rejected with 400 before the call. A choice question takes 2 to 255 options and a score question 2 to 255 levels; Gemini checks both.
* Text input is sent as is, and structured input as its JSON text. Messages are written out as described under [Conversation History](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md): one speaker's messages as their content, several speakers' with a role label each.
* input_image parts become image blocks: a base64 data URL as its data, and an HTTPS URL as a URI whose media type is read from its extension (a URL without an image extension is rejected; send it as a data URL). Images sent by reference (with an id) are rejected.
* input_file parts become audio, video, or document blocks by their mime_type: audio/*, video/*, or application/pdf. Bytes go as base64 data, and a url as the block's URI: an HTTPS URL up to 15 MB, or a Files API URI. Gemini does not read YouTube or gs:// URLs here. See [Files](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md).
* detail maps to Gemini's media resolution on images and video: low and high as they are, original to the highest resolution the block takes (ultra_high for images, high for video), and auto leaves it to Gemini.

## 12. Decisions (cont. 2)

* Usage reports the input tokens as prompt_tokens, split into text, image, and audio tokens in prompt_tokens_details (video frames and PDF pages count as image tokens). Decisions generate no output tokens, so only input is billed. Cost is the input tokens times the model's input_cost_per_token_decisions. If your pricing data has no entry for the model, add a [pricing override](by-subject/bifrost/providers/bifrost-providers-custom-pricing.md) for the decisions request type; Google's list price of \$0.10 per million input tokens is 0.0000001.

Only gemini-decision-* models are served on this endpoint, unless the model's datasheet entry says otherwise. A decision request for any other Gemini model, such as gemini-3-flash, returns unsupported_operation, or is emulated through the Responses API when the [compat plugin's](by-subject/bifrost/features/bifrost-features-compat-plugin.md) convert_decision_to_responses is on. A custom provider on the Gemini base serves the same models.

Decision errors carry Gemini's error code as a string, which Bifrost returns as the error's code: invalid_request for a request Gemini rejects (400), not_found for a model it does not serve on this endpoint (404), and safety, prohibited_content, blocklist, image_safety, or content_blocked when its safety filters block the input (400). A rejected API key comes back in Google's usual error format.

Decisions run on the Gemini API only. Vertex AI does not serve them yet, so vertex/ decision requests return unsupported_operation.
