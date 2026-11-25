---
title: "Adding a new provider: Step 2: Add Provider Icon (ui/lib/constants/icons.tsx)"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adding a new provider: Step 2: Add Provider Icon (ui/lib/constants/icons.tsx)."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-15.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-17.md
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adding a new provider: Step 2: Add Provider Icon (ui/lib/constants/icons.tsx).

## Step 2: Add Provider Icon (ui/lib/constants/icons.tsx)

Create an SVG icon for your provider. You can use the provider's official brand icon or a placeholder.

```typescript theme={null}
export const ProviderIcons = {
    // ... existing providers

    [providername]: ({ size = "md", className = "" }: IconProps) => {
        const resolvedSize = resolveSize(size);

        return (
            <svg height="1em" viewBox="0 0 24 24" width="1em" xmlns="http://www.w3.org/2000/svg">
                <title>ProviderName</title>
                {/* Add your SVG path here */}
                <path d="..." fill="#HexColor"></path>
            </svg>
        );
    },
} as const;
```

Tips:

* Get the official icon from the provider's brand assets or press kit
* Ensure the SVG is properly formatted and viewBox is set to "0 0 24 24"
* Use the provider's brand color for the fill attribute
* Keep the icon simple and recognizable at small sizes

## Step 3: Register Provider Name (ui/lib/constants/logs.ts)

#### a. Add to Known Providers List

```typescript theme={null}
export const KnownProvidersNames = [
    "anthropic",
    "azure",
    "bedrock",
    // ... other providers
    "[providername]",  // Add your provider name (lowercase)
] as const;
```

#### b. Add Provider Label

```typescript theme={null}
export const ProviderLabels: Record<ProviderName, string> = {
    anthropic: "Anthropic",
    azure: "Azure",
    bedrock: "AWS Bedrock",
    // ... other providers
    [providername]: "ProviderName",  // Add display name (proper capitalization)
} as const;
```

Example:

```typescript theme={null}
huggingface: "HuggingFace",
cerebras: "Cerebras",
```

## Step 4: Update OpenAPI Specification (docs/openapi/openapi.json)

Add your provider to the API documentation's provider enum:

```json theme={null}
{
    "type": "string",
    "enum": [
        "openai",
        "anthropic",
        "azure",
        "bedrock",
        // ... other providers
        "[providername]"
    ],
    "description": "AI model provider",
    "example": "openai"
}
```

Location: Search for the "AI model provider" description in docs/openapi/openapi.json and add your provider to the enum array.

## Step 5: Update Configuration Schema (transports/config.schema.json)

#### a. Add Provider to Providers Object

```json theme={null}
{
    "providers": {
        "type": "object",
        "properties": {
            "openai": { "$ref": "#/$defs/provider" },
            "anthropic": { "$ref": "#/$defs/provider" },
            // ... other providers
            "[providername]": { "$ref": "#/$defs/provider" }
        }
    }
}
```

#### b. Add to Fallback Provider Enum

```json theme={null}
{
    "fallbacks": {
        "items": {
            "properties": {
                "provider": {
                    "type": "string",
                    "enum": [
                        "openai",
                        "anthropic",
                        // ... other providers
                        "[providername]"
                    ]
                }
            }
        }
    }
}
```

Location: Search for "fallbacks" in transports/config.schema.json and add your provider to both locations.

## Step 6: Update UI README (ui/README.md)

Add your provider to the list of supported providers:

```markdown theme={null}
## Provider Configuration

Manage all your AI providers from a unified interface:

- **Supported Providers**: OpenAI, Azure, Anthropic, AWS Bedrock, Cohere,
  Google Vertex AI, Mistral, Ollama, Parasail, Elevenlabs, SGLang, Cerebras,
  Groq, Gemini, OpenRouter, ProviderName
```

Example:

```markdown theme={null}
- **Supported Providers**: OpenAI, Azure, Anthropic, AWS Bedrock, Cohere,
  Google Vertex AI, Mistral, Ollama, Parasail, Elevenlabs, SGLang, Cerebras,
  Groq, Gemini, OpenRouter, HuggingFace
```
