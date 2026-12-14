---
title: "Custom Pricing: Image costs"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/custom-pricing.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Custom Pricing: Image costs."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-6.md
  - by-subject/bifrost/providers/bifrost-providers-custom-pricing-8.md
---

# Custom Pricing

> Source: https://docs.getbifrost.ai/providers/custom-pricing.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Custom Pricing: Image costs.

## Image costs

| Field | Description |
| - | - |
| input_cost_per_image | Cost per input image |
| output_cost_per_image | Cost per generated image |
| input_cost_per_pixel | Cost per input pixel |
| output_cost_per_pixel | Cost per output pixel |
| input_cost_per_image_token | Cost per image input token |
| output_cost_per_image_token | Cost per image output token |
| output_cost_per_image_low_quality | Generated image - low quality |
| output_cost_per_image_medium_quality | Generated image - medium quality |
| output_cost_per_image_high_quality | Generated image - high quality |
| output_cost_per_image_auto_quality | Generated image - auto quality |
| output_cost_per_image_above_512_and_512_pixels | Generated image at or above 512×512 |
| output_cost_per_image_above_1024_and_1024_pixels | Generated image at or above 1024×1024 |
| output_cost_per_image_above_1024_and_1536_pixels | Generated image at or above 1024×1536 |
| output_cost_per_image_above_1536_and_1024_pixels | Generated image at or above 1536×1024 |
| output_cost_per_image_above_2048_and_2048_pixels | Generated image at or above 2048×2048 |
| output_cost_per_image_above_4096_and_4096_pixels | Generated image at or above 4096×4096 |
| output_cost_per_image_above_4_megapixels | Generated image output at or above 4 megapixels |
| output_cost_per_image_above_8_megapixels | Generated image output at or above 8 megapixels |
| output_cost_per_image_above_16_megapixels | Generated image output at or above 16 megapixels |
| output_cost_per_image_above_32_megapixels | Generated image output at or above 32 megapixels |
| output_cost_per_image_above_64_megapixels | Generated image output at or above 64 megapixels |
| output_cost_per_image_premium_image | Generated image - premium image |
| output_cost_per_image_above_512_and_512_pixels_and_premium_image | Generated image at or above 512×512, premium image |

## Image costs (cont. 1)

| Field | Description |
| - | - |
| output_cost_per_image_above_1024_and_1024_pixels_and_premium_image | Generated image at or above 1024×1024, premium image |
| output_cost_per_image_above_1024_and_1024_pixels_low_quality | Generated image at or above 1024×1024, low quality |
| output_cost_per_image_above_1024_and_1536_pixels_low_quality | Generated image at or above 1024×1536, low quality |
| output_cost_per_image_above_1536_and_1024_pixels_low_quality | Generated image at or above 1536×1024, low quality |
| output_cost_per_image_above_1024_and_1024_pixels_medium_quality | Generated image at or above 1024×1024, medium quality |
| output_cost_per_image_above_1024_and_1536_pixels_medium_quality | Generated image at or above 1024×1536, medium quality |
| output_cost_per_image_above_1536_and_1024_pixels_medium_quality | Generated image at or above 1536×1024, medium quality |
| output_cost_per_image_above_1024_and_1024_pixels_high_quality | Generated image at or above 1024×1024, high quality |
| output_cost_per_image_above_1024_and_1536_pixels_high_quality | Generated image at or above 1024×1536, high quality |
| output_cost_per_image_above_1536_and_1024_pixels_high_quality | Generated image at or above 1536×1024, high quality |
| output_cost_per_image_above_1024_and_1024_pixels_standard_quality | Generated image at or above 1024×1024, standard quality |
| output_cost_per_image_above_1024_and_1536_pixels_standard_quality | Generated image at or above 1024×1536, standard quality |
| output_cost_per_image_above_1536_and_1024_pixels_standard_quality | Generated image at or above 1536×1024, standard quality |

> [!NOTE]
>
> The megapixel rates are available in Bifrost v2.0.0 and above.

## Image costs (cont. 2)

When several per-image rates could apply, the most specific one wins: a joint size and quality
rate first, then a quality-only rate, then a size-only rate, then the flat output_cost_per_image.
The 1024×1536 and 1536×1024 thresholds have the same pixel count, so they are matched on width
and height rather than on the total. An image that clears both (width at least 1536 and height at
least 1536) is billed at the 1536×1024 rate, which is checked first.
