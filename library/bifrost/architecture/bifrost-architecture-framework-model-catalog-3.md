---
title: "Model Catalog: Pricing Data Structure (cont. 1)"
category: architecture
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/architecture/framework/model-catalog.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Model Catalog: Pricing Data Structure (cont. 1)."
relates_to:
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog.md
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog-2.md
  - by-subject/bifrost/architecture/bifrost-architecture-framework-model-catalog-4.md
---

# Model Catalog

> Source: https://docs.getbifrost.ai/architecture/framework/model-catalog.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Model Catalog: Pricing Data Structure (cont. 1).

## Pricing Data Structure (cont. 1)

```go theme={null}
// PricingEntry represents a single model's pricing information.
// The fields below are an excerpt - see framework/modelcatalog/main.go for the full definition.
type PricingEntry struct {
    BaseModel string `json:"base_model,omitempty"`
    Provider  string `json:"provider"`
    Mode      string `json:"mode"`

    // Costs - Text
    InputCostPerToken                 float64  `json:"input_cost_per_token"`
    OutputCostPerToken                float64  `json:"output_cost_per_token"`
    InputCostPerTokenBatches          *float64 `json:"input_cost_per_token_batches,omitempty"`
    OutputCostPerTokenBatches         *float64 `json:"output_cost_per_token_batches,omitempty"`
    InputCostPerTokenPriority         *float64 `json:"input_cost_per_token_priority,omitempty"`
    OutputCostPerTokenPriority        *float64 `json:"output_cost_per_token_priority,omitempty"`
    InputCostPerTokenDecisions        *float64 `json:"input_cost_per_token_decisions,omitempty"`
    OutputCostPerTokenDecisions       *float64 `json:"output_cost_per_token_decisions,omitempty"`
    InputCostPerTokenAbove100kTokens  *float64 `json:"input_cost_per_token_above_100k_tokens,omitempty"`
    OutputCostPerTokenAbove100kTokens *float64 `json:"output_cost_per_token_above_100k_tokens,omitempty"`
    InputCostPerTokenAbove200kTokens  *float64 `json:"input_cost_per_token_above_200k_tokens,omitempty"`
    OutputCostPerTokenAbove200kTokens *float64 `json:"output_cost_per_token_above_200k_tokens,omitempty"`

    // Costs - Cache
    CacheCreationInputTokenCost                        *float64 `json:"cache_creation_input_token_cost,omitempty"`
    CacheReadInputTokenCost                            *float64 `json:"cache_read_input_token_cost,omitempty"`
    CacheCreationInputTokenCostAbove200kTokens         *float64 `json:"cache_creation_input_token_cost_above_200k_tokens,omitempty"`
    CacheReadInputTokenCostAbove200kTokens             *float64 `json:"cache_read_input_token_cost_above_200k_tokens,omitempty"`
    CacheCreationInputTokenCostAbove1hr                *float64 `json:"cache_creation_input_token_cost_above_1hr,omitempty"`
    CacheCreationInputTokenCostAbove1hrAbove200kTokens *float64 `json:"cache_creation_input_token_cost_above_1hr_above_200k_tokens,omitempty"`
    CacheCreationInputTokenCostAbove100kTokens         *float64 `json:"cache_creation_input_token_cost_above_100k_tokens,omitempty"`
    CacheReadInputTokenCostAbove100kTokens             *float64 `json:"cache_read_input_token_cost_above_100k_tokens,omitempty"`
    CacheCreationInputTokenCostAbove1hrAbove100kTokens *float64 `json:"cache_creation_input_token_cost_above_1hr_above_100k_tokens,omitempty"`
    CacheCreationInputTokenCostAbove12hr *float64 `json:"cache_creation_input_token_cost_above_12hr,omitempty"`
    CacheCreationInputTokenCostAbove12hrAbove272kTokens *float64 `json:"cache_creation_input_token_cost_above_12hr_above_272k_tokens,omitempty"`
    CacheCreationInputTokenCostAbove12hrPriority        *float64 `json:"cache_creation_input_token_cost_above_12hr_priority,omitempty"`
    CacheCreationInputTokenCostAbove12hrAbove272kTokensPriority *float64 `json:"cache_creation_input_token_cost_above_12hr_above_272k_tokens_priority,omitempty"`
    CacheCreationInputTokenCostAbove12hrFlex            *float64 `json:"cache_creation_input_token_cost_above_12hr_flex,omitempty"`
    CacheCreationInputTokenCostAbove12hrAbove272kTokensFlex *float64 `json:"cache_creation_input_token_cost_above_12hr_above_272k_tokens_flex,omitempty"`
    CacheCreationInputTokenCostAbove12hrUltrafast       *float64 `json:"cache_creation_input_token_cost_above_12hr_ultrafast,omitempty"`
    CacheCreationInputTokenCostAbove12hrAbove272kTokensUltrafast *float64 `json:"cache_creation_input_token_cost_above_12hr_above_272k_tokens_ultrafast,omitempty"`
    CacheCreationInputAudioTokenCost                   *float64 `json:"cache_creation_input_audio_token_cost,omitempty"`
    CacheReadInputTokenCostPriority                    *float64 `json:"cache_read_input_token_cost_priority,omitempty"`

    // Costs - Image
    InputCostPerImage                             *float64 `json:"input_cost_per_image,omitempty"`
    InputCostPerPixel                             *float64 `json:"input_cost_per_pixel,omitempty"`
    OutputCostPerImage                            *float64 `json:"output_cost_per_image,omitempty"`
    OutputCostPerPixel                            *float64 `json:"output_cost_per_pixel,omitempty"`
    OutputCostPerImagePremiumImage                *float64 `json:"output_cost_per_image_premium_image,omitempty"`
    OutputCostPerImageAbove512x512Pixels          *float64 `json:"output_cost_per_image_above_512_and_512_pixels,omitempty"`
    OutputCostPerImageAbove512x512PixelsPremium   *float64 `json:"output_cost_per_image_above_512_and_512_pixels_and_premium_image,omitempty"`
    OutputCostPerImageAbove1024x1024Pixels        *float64 `json:"output_cost_per_image_above_1024_and_1024_pixels,omitempty"`
    OutputCostPerImageAbove1024x1024PixelsPremium *float64 `json:"output_cost_per_image_above_1024_and_1024_pixels_and_premium_image,omitempty"`
    OutputCostPerImageAbove1024x1536Pixels        *float64 `json:"output_cost_per_image_above_1024_and_1536_pixels,omitempty"`
    OutputCostPerImageAbove1536x1024Pixels        *float64 `json:"output_cost_per_image_above_1536_and_1024_pixels,omitempty"`
    OutputCostPerImageAbove2048x2048Pixels        *float64 `json:"output_cost_per_image_above_2048_and_2048_pixels,omitempty"`
    OutputCostPerImageAbove4096x4096Pixels        *float64 `json:"output_cost_per_image_above_4096_and_4096_pixels,omitempty"`
    OutputCostPerImageAbove4Megapixels             *float64 `json:"output_cost_per_image_above_4_megapixels,omitempty"`
    OutputCostPerImageAbove8Megapixels             *float64 `json:"output_cost_per_image_above_8_megapixels,omitempty"`
    OutputCostPerImageAbove16Megapixels            *float64 `json:"output_cost_per_image_above_16_megapixels,omitempty"`
    OutputCostPerImageAbove32Megapixels             *float64 `json:"output_cost_per_image_above_32_megapixels,omitempty"`
    OutputCostPerImageAbove64Megapixels             *float64 `json:"output_cost_per_image_above_64_megapixels,omitempty"`
    OutputCostPerImageLowQuality                  *float64 `json:"output_cost_per_image_low_quality,omitempty"`
    OutputCostPerImageMediumQuality               *float64 `json:"output_cost_per_image_medium_quality,omitempty"`
    OutputCostPerImageHighQuality                 *float64 `json:"output_cost_per_image_high_quality,omitempty"`
    OutputCostPerImageAutoQuality                 *float64 `json:"output_cost_per_image_auto_quality,omitempty"`
    OutputCostPerImageAbove1024x1024PixelsLowQuality      *float64 `json:"output_cost_per_image_above_1024_and_1024_pixels_low_quality,omitempty"`
    OutputCostPerImageAbove1024x1536PixelsLowQuality      *float64 `json:"output_cost_per_image_above_1024_and_1536_pixels_low_quality,omitempty"`
    OutputCostPerImageAbove1536x1024PixelsLowQuality      *float64 `json:"output_cost_per_image_above_1536_and_1024_pixels_low_quality,omitempty"`
    OutputCostPerImageAbove1024x1024PixelsMediumQuality   *float64 `json:"output_cost_per_image_above_1024_and_1024_pixels_medium_quality,omitempty"`
    OutputCostPerImageAbove1024x1536PixelsMediumQuality   *float64 `json:"output_cost_per_image_above_1024_and_1536_pixels_medium_quality,omitempty"`
    OutputCostPerImageAbove1536x1024PixelsMediumQuality   *float64 `json:"output_cost_per_image_above_1536_and_1024_pixels_medium_quality,omitempty"`
    OutputCostPerImageAbove1024x1024PixelsHighQuality     *float64 `json:"output_cost_per_image_above_1024_and_1024_pixels_high_quality,omitempty"`
    OutputCostPerImageAbove1024x1536PixelsHighQuality     *float64 `json:"output_cost_per_image_above_1024_and_1536_pixels_high_quality,omitempty"`
    OutputCostPerImageAbove1536x1024PixelsHighQuality     *float64 `json:"output_cost_per_image_above_1536_and_1024_pixels_high_quality,omitempty"`
    OutputCostPerImageAbove1024x1024PixelsStandardQuality *float64 `json:"output_cost_per_image_above_1024_and_1024_pixels_standard_quality,omitempty"`
    OutputCostPerImageAbove1024x1536PixelsStandardQuality *float64 `json:"output_cost_per_image_above_1024_and_1536_pixels_standard_quality,omitempty"`
    OutputCostPerImageAbove1536x1024PixelsStandardQuality *float64 `json:"output_cost_per_image_above_1536_and_1024_pixels_standard_quality,omitempty"`
    // Costs - Audio/Video
    InputCostPerAudioToken      *float64 `json:"input_cost_per_audio_token,omitempty"`
    InputCostPerAudioPerSecond  *float64 `json:"input_cost_per_audio_per_second,omitempty"`
    InputCostPerSecond          *float64 `json:"input_cost_per_second,omitempty"`
    InputCostPerVideoPerSecond  *float64 `json:"input_cost_per_video_per_second,omitempty"`
    OutputCostPerAudioToken     *float64 `json:"output_cost_per_audio_token,omitempty"`
    OutputCostPerVideoPerSecond *float64 `json:"output_cost_per_video_per_second,omitempty"`
    OutputCostPerSecond         *float64 `json:"output_cost_per_second,omitempty"`

    // Azure Voice Live rates, used on Voice Live turns in place of the matching rates above when set
    InputCostPerTokenVoiceLive                     *float64 `json:"input_cost_per_token_voice_live,omitempty"`
    OutputCostPerTokenVoiceLive                    *float64 `json:"output_cost_per_token_voice_live,omitempty"`
    CacheReadInputTokenCostVoiceLive               *float64 `json:"cache_read_input_token_cost_voice_live,omitempty"`
    InputCostPerAudioTokenVoiceLive                *float64 `json:"input_cost_per_audio_token_voice_live,omitempty"`
    OutputCostPerAudioTokenVoiceLive               *float64 `json:"output_cost_per_audio_token_voice_live,omitempty"`
    InputCostPerStandardSpeechAudioTokenVoiceLive  *float64 `json:"input_cost_per_standard_speech_audio_token_voice_live,omitempty"`
    OutputCostPerStandardSpeechAudioTokenVoiceLive *float64 `json:"output_cost_per_standard_speech_audio_token_voice_live,omitempty"`
    InputCostPerCustomSpeechAudioTokenVoiceLive    *float64 `json:"input_cost_per_custom_speech_audio_token_voice_live,omitempty"`
    OutputCostPerCustomSpeechAudioTokenVoiceLive   *float64 `json:"output_cost_per_custom_speech_audio_token_voice_live,omitempty"`

    // Realtime avatar rates, per billable second an avatar runs
    OutputCostPerAvatarSecond       *float64 `json:"output_cost_per_avatar_second,omitempty"`
    OutputCostPerCustomAvatarSecond *float64 `json:"output_cost_per_custom_avatar_second,omitempty"`

    OutputCostPerVideoPerSecond480p  *float64 `json:"output_cost_per_video_per_second_480p,omitempty"`
    OutputCostPerVideoPerSecond720p  *float64 `json:"output_cost_per_video_per_second_720p,omitempty"`
    OutputCostPerVideoPerSecond1024p *float64 `json:"output_cost_per_video_per_second_1024p,omitempty"`
    OutputCostPerVideoPerSecond1080p *float64 `json:"output_cost_per_video_per_second_1080p,omitempty"`
    OutputCostPerVideoPerSecond4k    *float64 `json:"output_cost_per_video_per_second_4k,omitempty"`

    OutputCostPerVideoToken *float64 `json:"output_cost_per_video_token,omitempty"`

    // Costs - Other
    SearchContextCostPerQuery     *float64 `json:"search_context_cost_per_query,omitempty"`
    WebSearchCostPerRequest       *float64 `json:"web_search_cost_per_request,omitempty"`
    InputCostPerQuery             *float64 `json:"input_cost_per_query,omitempty"`
    CodeInterpreterCostPerSession *float64 `json:"code_interpreter_cost_per_session,omitempty"`
    CostPerRequest                *float64 `json:"cost_per_request,omitempty"`

    // Costs - Time of day
    OffPeakCostMultiplier *float64           `json:"off_peak_cost_multiplier,omitempty"`
    PeakHours             *PeakHoursSchedule `json:"peak_hours,omitempty"`
}
```
