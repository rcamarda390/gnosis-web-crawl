---
title: "Custom Pricing: Cache costs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Pricing: Cache costs."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-5.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-7.md
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Pricing: Cache costs.

## Cache costs

| Field | Description |
| - | - |
| cache_creation_input_token_cost | Cost to write a token to the prompt cache |
| cache_read_input_token_cost | Cost to read a cached input token |
| cache_creation_input_token_cost_above_200k_tokens | Cache creation above 200k context |
| cache_read_input_token_cost_above_200k_tokens | Cache read above 200k context |
| cache_read_input_token_cost_above_200k_tokens_priority | Cache read above 200k context for priority requests |
| cache_read_input_token_cost_priority | Priority cache read cost |
| cache_read_input_token_cost_ultrafast | Ultrafast cache read cost |
| cache_read_input_token_cost_flex | Flex cache read cost |
| cache_read_input_token_cost_above_272k_tokens | Cache read above 272k context |
| cache_read_input_token_cost_above_272k_tokens_priority | Cache read above 272k context for priority requests |
| cache_read_input_token_cost_flex_above_272k_tokens | Cache read above 272k context for flex requests |
| cache_read_input_token_cost_above_272k_tokens_ultrafast | Cache read above 272k context for ultrafast requests |
| cache_read_input_image_token_cost | Cache read cost for image tokens |
| cache_creation_input_audio_token_cost | Cache creation cost for audio tokens |
| cache_creation_input_token_cost_above_1hr | Cache creation cost for 1hr+ TTL entries |
| cache_creation_input_token_cost_above_1hr_above_200k_tokens | Cache creation cost for 1hr+ TTL entries above 200k context |
| cache_creation_input_token_cost_above_100k_tokens | Cache creation above 100k context |
| cache_read_input_token_cost_above_100k_tokens | Cache read above 100k context |
| cache_creation_input_token_cost_above_1hr_above_100k_tokens | Cache creation cost for 1hr+ TTL entries above 100k context |
| cache_creation_input_token_cost_above_272k_tokens | Cache creation above 272k context |
| cache_creation_input_token_cost_flex | Flex cache creation cost |

## Cache costs (cont. 1)

| Field | Description |
| - | - |
| cache_creation_input_token_cost_flex_above_272k_tokens | Cache creation above 272k context for flex requests |
| cache_creation_input_token_cost_priority | Priority cache creation cost |
| cache_creation_input_token_cost_above_272k_tokens_priority | Cache creation above 272k context for priority (OpenAI Fast mode) requests |
| cache_creation_input_token_cost_ultrafast | Ultrafast cache creation cost |
| cache_creation_input_token_cost_above_272k_tokens_ultrafast | Cache creation above 272k context for ultrafast requests |
| cache_creation_input_token_cost_fast | Cache creation cost for fast-mode requests (flat across the full context window - no tiering) |
| cache_creation_input_token_cost_above_1hr_fast | Cache creation cost for fast-mode requests with 1hr+ TTL entries |
| cache_creation_input_token_cost_above_12hr | Cache creation cost for OpenAI 12h TTL entries |
| cache_creation_input_token_cost_above_12hr_above_272k_tokens | Cache creation above 272k context for OpenAI 12h TTL entries |
| cache_creation_input_token_cost_above_12hr_priority | Priority cache creation cost for OpenAI 12h TTL entries |
| cache_creation_input_token_cost_above_12hr_above_272k_tokens_priority | Cache creation above 272k context for priority requests with OpenAI 12h TTL entries |
| cache_creation_input_token_cost_above_12hr_flex | Flex cache creation cost for OpenAI 12h TTL entries |
| cache_creation_input_token_cost_above_12hr_above_272k_tokens_flex | Cache creation above 272k context for flex requests with OpenAI 12h TTL entries |
| cache_creation_input_token_cost_above_12hr_ultrafast | Ultrafast cache creation cost for OpenAI 12h TTL entries |
| cache_creation_input_token_cost_above_12hr_above_272k_tokens_ultrafast | Cache creation above 272k context for ultrafast requests with OpenAI 12h TTL entries |
| cache_read_input_token_cost_fast | Cache read cost for fast-mode requests (flat across the full context window - no tiering) |
