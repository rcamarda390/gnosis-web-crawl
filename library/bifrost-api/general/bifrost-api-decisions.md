---
title: "Decisions"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#decisions
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Decisions."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-decisions-2.md
---

# Decisions

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#decisions · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Decisions.

Structured decisions evaluated against annotated function-tool definitions

Operations: 1.

## POST /v1/decisions

Evaluate a decision

Asks a list of questions about some input and returns one typed answer
per question, in order, with per-answer confidence and probabilities.
Served by any decision model: Typesafe's jev models (and Laya, Nimble,
and Clef), or any chat model through structured output.

The map form (a state plus questions keyed by name) is deprecated but
still served; a map-form request is answered in the map form.

Images sent by reference to Typesafe can also come as a multipart request:
the JSON in a part named request, and each image in its own file part,
named by the image part's name.

Operation ID: createDecision. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/decisions: request body

Required: yes.

Content type: application/json. Schema: one of: DecisionRequest, DecisionMapFormRequest

## POST /v1/decisions: request body (cont. 1)

- variant 1: DecisionRequest
  - model: string, required. Model in provider/model format
  - input: one of: string, array of DecisionInputItem, object, null, required. The evidence. A string of text; a conversation, as an array of messages (with text, JSON, and image parts; images are read only by providers that accept them), function and custom tool calls, and their outputs; an object of structured data (passed to Typesafe-based models as their state); or null.
  - questions: array of DecisionQuestion, required. Questions in the order asked. Answers follow the same order.
    - type: string, required. How the question is decided. predicate yields the probability a condition is true (Typesafe's noul), choice one of the choices, score a probability-weighted level index that may fall between levels, box the edges of a box around the instructions' subject in an image (Typesafe Jev 1.14).. One of: predicate, choice, score, box
    - name: string. Optional name; the answer carries it back
    - instructions: one of: string, array of DecisionInstructionPart, object, array of any. Instructions for this question. A string; a list of input_text, input_image, and input_json parts, which give the question its own images (OpenAI's decision models read them as parts; other providers receive the list as structured data); or other structured data preserved losslessly for providers that accept it.
    - criteria: object. Predicate only, read by Typesafe-based models. Optional descriptions of the true and false outcomes. Other providers add them to the instructions.
      - true: any. A string, or structured data
      - false: any. A string, or structured data
    - choices: array of object. Choice only. The selectable values.
      - value: one of: string, boolean, required. A string or a boolean
      - description: any. A string, or structured data
    - levels: array of object. Score only. The ordered levels.
      - label: string, required
