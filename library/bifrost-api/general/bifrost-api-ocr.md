---
title: "OCR"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#ocr
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OCR."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-ocr-2.md
---

# OCR

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#ocr · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OCR.

Optical character recognition for documents and images

Operations: 1.

## POST /v1/ocr

Perform OCR

Extracts text and content from documents or images using optical character recognition.
Supports PDF URLs, base64-encoded documents, and image URLs.

Operation ID: performOCR. Auth: BearerAuth or VirtualKeyAuth or ApiKeyAuth.

## POST /v1/ocr: request body

Required: yes.

Content type: application/json. Schema: OCRRequest

- model: string, required. Model in provider/model format
- id: string. Optional unique identifier for the request
- document: OCRDocument, required
  - type: string. Type of document input: - document_url: A PDF URL or base64 data URL - image_url: An image URL. One of: document_url, image_url
  - document_url: string. URL or base64 data URL of the document (required when type is document_url)
  - image_url: string. URL of the image to process (required when type is image_url)
  - variant 1: object
    - type: string, required. One of: document_url
  - variant 2: object
    - type: string, required. One of: image_url
- fallbacks: array of string. Fallback models in provider/model format
- include_image_base64: boolean. Whether to include base64-encoded images in the response
- pages: array of integer. Specific page indices to process (0-based)
- image_limit: integer. Maximum number of images to extract per page
- image_min_size: integer. Minimum image size in pixels to extract
- table_format: string. Format for extracted tables (e.g., "markdown", "html")
- extract_header: boolean. Whether to extract page headers
- extract_footer: boolean. Whether to extract page footers
- confidence_scores_granularity: string. Granularity of confidence scores to include in the response. One of: page, block, word, document
- bbox_annotation_format: one of: object, object. Format for bounding box annotations. Supports text, json_object, and json_schema modes.
  - type: string, required. The format type. One of: text, json_object, json_schema
  - json_schema: object. JSON schema definition (required when type is json_schema)
    - schema: object. The JSON schema
    - name: string. Name of the schema
    - strict: boolean. Whether to enforce strict validation
  - variant 1: object
    - type: string. One of: text, json_object
  - variant 2: object
    - type: string, required. One of: json_schema

## POST /v1/ocr: request body (cont. 1)

- document_annotation_format: one of: object, object. Format for document-level annotations. Supports text, json_object, and json_schema modes.
  - type: string, required. The format type. One of: text, json_object, json_schema
  - json_schema: object. JSON schema definition (required when type is json_schema)
    - schema: object. The JSON schema
    - name: string. Name of the schema
    - strict: boolean. Whether to enforce strict validation
  - variant 1: object
    - type: string. One of: text, json_object
  - variant 2: object
    - type: string, required. One of: json_schema
- document_annotation_prompt: string. Custom prompt for document annotation

## POST /v1/ocr: responses

Response 200: Successful response

Content type: application/json. Schema: OCRResponse
