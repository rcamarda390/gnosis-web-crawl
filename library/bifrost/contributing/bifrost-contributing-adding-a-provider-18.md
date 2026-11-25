---
title: "Adding a new provider: Required Sections"
category: contributing
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/contributing/adding-a-provider.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Adding a new provider: Required Sections."
relates_to:
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-17.md
  - by-subject/bifrost/contributing/bifrost-contributing-adding-a-provider-19.md
---

# Adding a new provider

> Source: https://docs.getbifrost.ai/contributing/adding-a-provider.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Adding a new provider: Required Sections.

## Required Sections

#### 1. Front Matter (Frontmatter)

```yaml theme={null}
---
title: "[Provider Full Name]"
description: "[Brief description] - parameter mapping, [key features], and [auth method]"
icon: "[icon letter or emoji]"
---
```

Example:

```yaml theme={null}
---
title: "Groq"
description: "Groq API conversion guide - OpenAI-compatible format, parameter handling, text completion fallback, streaming, and tool support"
icon: "g"
---
```

#### 2. Overview Section

Start with a brief overview explaining:

* What the provider is and its key characteristics
* How Bifrost converts requests to/from this provider's format
* List of major transformation features

Template:

```markdown theme={null}
## Overview

[Provider Name] is a **[type: OpenAI-compatible/custom API/local-first]** provider offering [key features]. Bifrost converts requests to [Provider]'s expected format with [specific features]. Key characteristics:
- **[Feature 1]** - brief description
- **[Feature 2]** - brief description
- **[Feature 3]** - brief description
```

#### 3. Supported Operations Table

Create a table showing which operations are supported:

```markdown theme={null}
### Supported Operations

| Operation | Non-Streaming | Streaming | Endpoint | Notes |
|-----------|---------------|-----------|----------|-------|
| Chat Completions | ✅ | ✅ | `/v1/chat/completions` | |
| Text Completions | ❌ | ❌ | Not supported | |
| Embeddings | ✅ | ❌ | `/v1/embeddings` | |
| List Models | ✅ | ❌ | `/v1/models` | |
```

#### 4. Feature Sections (One per Supported Feature)

For each major feature (Chat Completions, Embeddings, etc.):

##### a. Request Parameters

```markdown theme={null}
## Request Parameters

### Parameter Mapping

| Parameter | Transformation | Notes |
|-----------|----------------|-------|
| `max_completion_tokens` | Direct pass-through | Minimum X tokens |
| `temperature` | Renamed to `temp` | Provider-specific name |
```

Include:

## Required Sections (cont. 1)

* OpenAI parameter name
* How it's transformed for the provider (renamed, dropped, etc.)
* Any special notes or constraints

##### b. Filtered/Dropped Parameters

```markdown theme={null}
### Filtered Parameters

Removed for [Provider] compatibility:
- `prompt_cache_key` - Not supported
- `store` - Not supported
```

##### c. Special Features

```markdown theme={null}
### [Feature Name]

Document any provider-specific features like:
- Reasoning/thinking support
- Special authentication
- Unique parameters
- Format conversions
```

##### d. Message Conversion

```markdown theme={null}
## Message Conversion

Content types supported:
- ✅ Text content
- ✅ Images (URL and base64)
- ❌ Audio input
```

##### e. Response Conversion

```markdown theme={null}
## Response Conversion

Field mapping from provider format back to Bifrost standard.
```

#### 5. Streaming Section (If Supported)

```markdown theme={null}
## Streaming

[Provider] uses **[protocol: SSE/WebSocket/custom]** streaming with:
- Request configuration: stream: true
- Event format: [description]
- End marker: [description]
```

#### 6. Authentication Section

```markdown theme={null}
## Authentication

**[Authentication Type]:**

```

Authorization: \[format]

```

[Additional details about key management, etc.]
```

#### 7. Configuration Section

```markdown theme={null}
## Configuration

**HTTP Settings:**
- **Base URL**: `[default URL]` (default)
- **API Version**: [version info]
- **Max Connections**: 5000 per host
- **Idle Timeout**: 60 seconds
```

#### 8. Caveats/Important Notes

Use collapsible accordion sections for limitations:

```markdown theme={null}
## Caveats

<Accordion title="[Caveat Title]">
**Severity**: [High/Medium/Low]
**Behavior**: [What happens]
**Impact**: [What breaks/changes]
**Code**: [File references if relevant]
</Accordion>

<Accordion title="[Another Caveat]">
...
</Accordion>
```

Common caveats to document:
