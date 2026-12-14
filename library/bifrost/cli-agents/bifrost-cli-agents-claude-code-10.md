---
title: "Claude Code: Names and descriptions in the /model picker"
category: cli-agents
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/cli-agents/claude-code.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Claude Code: Names and descriptions in the /model picker."
relates_to:
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-9.md
  - by-subject/bifrost/cli-agents/bifrost-cli-agents-claude-code-11.md
---

# Claude Code

> Source: https://docs.getbifrost.ai/cli-agents/claude-code.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Claude Code: Names and descriptions in the /model picker.

## Names and descriptions in the /model picker

Each model Bifrost lists has an id, a display_name and an optional description. Claude Code shows the name on the left of the picker and the description on the right. A model without a description reads "From gateway".

Bifrost picks the name in this order:

1. A display_name attribute set on the model in the model catalog.
2. The name the provider reports, unless Bifrost generated it from the ID (for example "Claude Fable 5 1").
3. The catalog name for the base model, such as "Claude Fable 5.1".

The description comes from the catalog description attribute first, then from the provider.

To set them, open Model Catalog, pick the model and click Edit Model Attributes. Fill in Description, and add a row under Other Attributes with the key display_name for a custom name. You can also write both through the API. PUT /api/models/catalog replaces the model's whole additional_attributes map, so include every attribute you want to keep, such as existing tags, in the request:

```bash theme={null}
curl -X PUT http://localhost:8080/api/models/catalog \
  -H "Content-Type: application/json" \
  -d '[{
    "model": "claude-opus-5-5",
    "provider": "anthropic",
    "additional_attributes": {
      "display_name": "Opus 5.5",
      "description": "Best for long refactors and hard debugging"
    }
  }]'
```

Bifrost reloads the catalog after each save, so the next /v1/models call returns the new values. Claude Code caches the list in ~/.claude/cache/gateway-models.json and refreshes it at startup, so restart Claude Code to see a change.

Attributes are stored per provider. When several providers serve the same model ID, Bifrost returns one row for that ID. A catalog display_name or description on any of those providers beats the provider-reported values, so setting them on one provider is enough. If you set different values on two providers, the one listed first wins, so keep them the same or set them on one provider only.

## Auto mode classifier compatibility

Claude Code can perform eligible auto mode classifier checks on the server without separate classifier requests. This requires both a supported Claude Code model name and an upstream platform that has server-side checks enabled.

When you use a Bifrost model alias, keep a recognizable Claude model name in the value sent by Claude Code. Provider prefixes are supported, so values such as bedrock/claude-sonnet-5-5 can work. An arbitrary alias such as sonnet-model can route to the same model in Bifrost but may not be recognized by Claude Code as an auto mode-compatible model.

For Bedrock models that require an inference profile, you can expose a recognizable alias from the Bedrock key and map it to the profile ID:

```text theme={null}
Claude Code model: bedrock/claude-sonnet-5-5
Bedrock key alias: claude-sonnet-5-5
Inference profile: global.anthropic.claude-sonnet-5-5
```

The exact profile name depends on the AWS account and region. Use a profile that the configured credentials can invoke.

> [!NOTE]
>
> Model naming is only one eligibility check. Anthropic enables server-side checks by platform, region, and credential. A correctly named model can still use local classifier requests if the upstream platform has not enabled the feature for that environment.

To verify the active session, run /status in Claude Code. Auto mode server should read Enabled. If Claude Code reports that the session is not eligible:

1. Confirm /model shows the intended provider and recognizable Claude model name.
2. Confirm the provider key maps that alias to a callable deployment or inference profile.
3. Check whether the upstream response contains delta.safeguard_results.
4. Make sure CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS is not set to 1.
