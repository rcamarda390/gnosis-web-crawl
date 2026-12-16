---
title: "OCR: POST /v1/ocr: responses (cont. 1)"
category: general
audience: agent
tags: ["bifrost-api"]
source_url: https://docs.getbifrost.ai/openapi/openapi-oss.json#ocr
last_reviewed: 2026-12-16
verified_against: "bifrost openapi-oss 1.0.0 2026-12-16"
task: "Use OCR: POST /v1/ocr: responses (cont. 1)."
relates_to:
  - by-subject/bifrost-api/general/bifrost-api-ocr.md
  - by-subject/bifrost-api/general/bifrost-api-ocr-3.md
---

# OCR

> Source: https://docs.getbifrost.ai/openapi/openapi-oss.json#ocr · Verified against: bifrost openapi-oss 1.0.0 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use OCR: POST /v1/ocr: responses (cont. 1).

## POST /v1/ocr: responses (cont. 1)

- model: string, required. Model used to perform OCR
- pages: array of OCRPage, required. Processed pages with extracted content
  - index: integer, required. Zero-based page index
  - markdown: string, required. Extracted text content in Markdown format
  - images: array of OCRPageImage. Images extracted from this page
    - id: string, required. Unique identifier for the image within the page
    - top_left_x: number, required. X coordinate of the top-left corner of the image bounding box
    - top_left_y: number, required. Y coordinate of the top-left corner of the image bounding box
    - bottom_right_x: number, required. X coordinate of the bottom-right corner of the image bounding box
    - bottom_right_y: number, required. Y coordinate of the bottom-right corner of the image bounding box
    - image_base64: string. Base64-encoded image data (present when include_image_base64 is true)
  - dimensions: OCRPageDimensions
    - dpi: integer, required. Dots per inch of the page
    - height: integer, required. Page height in pixels
    - width: integer, required. Page width in pixels
  - tables: array of object, nullable. Tables extracted from this page (present when table_format is set)
  - header: string, nullable. Header content extracted from this page (present when extract_header is true)
  - footer: string, nullable. Footer content extracted from this page (present when extract_footer is true)
  - confidence_scores: object, nullable. Confidence scores for this page (present when confidence_scores_granularity is set)
    - average_page_confidence_score: number. Average confidence score for the page
    - minimum_page_confidence_score: number. Minimum confidence score for the page
    - word_confidence_scores: array of number. Per-word confidence scores
- usage_info: OCRUsageInfo
  - pages_processed: integer, required. Number of pages processed
  - doc_size_bytes: integer, required. Size of the processed document in bytes

## POST /v1/ocr: responses (cont. 2)

- document_annotation: string. Document-level annotation if requested
- extra_fields: BifrostResponseExtraFields. Additional fields included in responses
  - request_type: string. Type of request that was made
  - pricing_request_type: string. Request type used for pricing, when it differs from request_type
  - routing_info: RoutingInfo. Which provider, model and key handled the attempt that produced this response or error, and what the caller asked for. Also sent as x-bifrost-routing-info-* response headers.
    - provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
    - model: string. Model sent to that provider
    - key: string. Name of the stored key used, never its ID or secret
    - resolved_key_alias: ResolvedKeyAlias. Set only when the requested model matched a model alias on the key
      - model_id: string, required. Model ID sent to the provider
      - model_name: string. Canonical model name, used for pricing and logs
      - model_family: string. Resolved model family
    - is_fallback: boolean. True when a fallback served the request or returned the error. Omitted when false.
    - primary_provider: ModelProvider. AI model provider identifier. One of: anthropic, azure, bedrock, bedrock_mantle, sagemaker, cerebras, cohere, deepseek, gemini, groq, mistral, ollama, opencode-go, opencode-zen, openai, parasail, perplexity, sgl, vertex, openrouter, elevenlabs, huggingface, nebius, xai, replicate, vllm, runway, runware, fireworks, sarvam, wafer, databricks, cloudflare, typesafe, minimax, byteplus, machgen, baseten, kimchi, soniox
