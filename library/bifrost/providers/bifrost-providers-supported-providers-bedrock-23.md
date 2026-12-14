---
title: "AWS Bedrock: Caveats"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use AWS Bedrock: Caveats."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-bedrock-22.md
---

# AWS Bedrock

> Source: https://docs.getbifrost.ai/providers/supported-providers/bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use AWS Bedrock: Caveats.

## Caveats

> [accordion] Image Format Restriction
>
> Severity: High Behavior: Only base64/data URI images supported; remote
> URLs not supported Impact: Requests with URL-based images fail Code:
> chat.go:image handling

> [accordion] Minimum Reasoning Budget (Claude)
>
> Severity: High
> Behavior: reasoning.max_tokens must be >= 1024
> Impact: Requests with lower values fail with error
> Code: chat.go:reasoning validation

> [accordion] System Message Extraction
>
> Severity: High Behavior: System messages removed from array, placed in
> separate system field Impact: Message array structure differs from input
> Code: chat.go:message conversion

> [accordion] Tool Message Grouping
>
> Severity: High Behavior: Consecutive tool messages merged into single
> user message Impact: Message count and structure changes Code:
> chat.go:tool message handling

> [accordion] Model Family-Specific Parameters
>
> Severity: Medium Behavior: Reasoning/thinking config varies
> significantly by model family Impact: Parameter mapping differs for Claude
> vs Nova vs other families Code: chat.go, utils.go:model detection

> [accordion] Text Completion Streaming Not Supported
>
> Severity: Medium Behavior: Text completion streaming returns error
> Impact: Streaming not available for legacy completions API Code:
> text.go:streaming

> [accordion] Structured Output via Tool
>
> Severity: Low Behavior: on models without native structured output,
> or with a schema Claude cannot enforce natively, response_format is
> converted to a special bf_so_* tool Impact: Tool call count and
> structure changes internally Code: utils.go:structured output handling

> [accordion] Deployment Region Prefix Handling
>
> Severity: Low Behavior: Model IDs with region prefixes matched against
> deployment config Impact: Model availability depends on deployment
> configuration Code: models.go:deployment matching
