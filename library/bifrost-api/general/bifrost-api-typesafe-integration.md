---
title: "Typesafe Integration"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#typesafe-integration
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use Typesafe Integration."
relates_to:
---

# Typesafe Integration

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#typesafe-integration · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use Typesafe Integration.

Typesafe compatible API endpoints (/typesafe/*)

Operations: 2.

## GET /typesafe/v1/models

List models (Typesafe format)

Lists available Typesafe models in the native shape. Typesafe documents no
upstream listing endpoint, so the catalog is served from Bifrost's model
datasheet.

Operation ID: typesafeListModels. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

### GET /typesafe/v1/models: responses

Response 200: Successful response

Content type: application/json. Schema: object

- models: array of object, required
  - name: string, required
  - description: string
  - release_date: string (date-time)

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError

## POST /typesafe/v1/systemone

Evaluate state (Typesafe format)

Evaluates state against a map of named questions using Typesafe's native
System One API. The request body matches Typesafe's native format; question
identifiers become result field names. Images are listed in assets and placed
by reference; send them base64 in JSON, or as file parts of a multipart request
whose request part holds the JSON. Bifrost adds the
TypeSafe-Danger-Zone-Images header Typesafe requires for images and box questions.

Operation ID: typesafeSystemOne. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /typesafe/v1/systemone: request body

Required: yes.

Content type: application/json. Schema: object

- state: one of: string, object, array of any, required. A plain string, or structured data (object or array) to evaluate.
- model: string, required. Typesafe model identifier (e.g. jev-1.14.0, jev-latest).
- assets: object, map of string to object. Images keyed by the reference string written wherever each belongs in the state, instructions, or criteria.
  - type: string. One of: image
  - format: string. Required with data_base64. One of: png, jpg, jpeg
  - data_base64: string. The image file, base64-encoded, without a data: prefix
  - part: string. In a multipart request, the name of the file part holding the image
- questions: object, map of string to object, required. Map of named questions.
  - type: string, required. Question type. noul returns a probability from 0 to 1, choice a selection with probabilities, score a probability-weighted rubric value, box the edges of a box around the instructions' subject in an image (Jev 1.14).. One of: noul, choice, score, box
  - instructions: one of: string, object, array of any, required. Question instructions. A string, or structured data.
  - criteria: one of: object, map of string to string, array of string. Optional true/false descriptions for noul; a map of option to description for choice (at most 255 options); an ordered array of 2-10 level descriptions for score.
Content type: multipart/form-data. Schema: object, map of string to string (binary)

- request: string, required. The JSON request, as for application/json, with each multipart asset's part naming a file part of this request.

## POST /typesafe/v1/systemone: responses

Response 200: Successful response in Typesafe's native shape

Content type: application/json. Schema: object

- model: string, required. Model version that performed the evaluation
- answers: object, map of string to object, required. Map matching question identifiers to answers
  - type: string, required. One of: noul, choice, score, box
  - noul: number. Probability from 0 to 1 (noul answers)
  - choice: string. Selected option (choice answers)
  - score: number. Probability-weighted value (score answers)
  - box: object. Box answers. Edges as fractions from 0 to 1 of the image, from its top-left
    - top: number, required
    - bottom: number, required
    - left: number, required
    - right: number, required
  - probabilities: object, map of string to number
  - legend: object, map of string to string
  - confidence: number
- usage: object
  - input_tokens: integer
  - output_tokens: integer

Response 400: Bad request. Schema: BifrostError

Response 500: Internal server error. Schema: BifrostError
