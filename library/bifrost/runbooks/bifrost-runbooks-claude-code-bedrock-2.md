---
title: "Set up Claude Code with Amazon Bedrock: 3. Setup harness"
category: runbooks
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/runbooks/claude-code-bedrock.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Set up Claude Code with Amazon Bedrock: 3. Setup harness."
relates_to:
  - by-subject/bifrost/runbooks/bifrost-runbooks-claude-code-bedrock.md
  - by-subject/bifrost/runbooks/bifrost-runbooks-claude-code-bedrock-3.md
---

# Set up Claude Code with Amazon Bedrock

> Source: https://docs.getbifrost.ai/runbooks/claude-code-bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Set up Claude Code with Amazon Bedrock: 3. Setup harness.

## 3. Setup harness

> [tab] With Edge installed
>
> Bifrost Edge provides the more seamless setup: it routes Claude Code traffic through Bifrost at the machine level, so you do not need to configure a gateway URL or virtual key in Claude Code.
>
> 1. Install or deploy Bifrost Edge by following [Deploy with MDM](by-subject/bifrost/edge/bifrost-edge-deployment-mdm.md). If Edge is already installed, skip this step.
> 2. Complete the one-time setup approval and sign in through your browser.
> 3. Open Edge from the menu bar or system tray, select the virtual key configured in the previous step, and confirm that Edge is connected.
> 4. Confirm that Claude Code is allowed by your organization's [AI app policy](by-subject/bifrost/edge/bifrost-edge-app-governance.md).
> 5. Install Claude Code using [Anthropic's installation guide](https://code.claude.com/docs/en/overview), then start it normally. No changes to .claude/settings.json, ANTHROPIC_BASE_URL, or ANTHROPIC_AUTH_TOKEN are required.
>
> Edge now routes Claude Code requests through Bifrost in the background. For more detail about the user experience, see [How Edge works](by-subject/bifrost/edge/bifrost-edge-how-it-works.md).

## 3. Setup harness (cont. 1)

> [tab] Without Edge installed
>
> Install Claude Code using [Anthropic's installation guide](https://code.claude.com/docs/en/overview). Then edit the most specific settings file that applies:
>
> * User: ~/.claude/settings.json
> * Project: .claude/settings.json
> * Personal project override: .claude/settings.local.json
>
> Remove a top-level model setting if one is present because it overrides the environment-based model selection below.
>
> ### Without gateway model discovery
>
> Use provider-qualified Bifrost deployment names for deterministic routing:
>
> ```json theme={null}
> {
>   "env": {
>     "ANTHROPIC_BASE_URL": "https://gateway.example.com/anthropic",
>     "ANTHROPIC_AUTH_TOKEN": "your-bifrost-virtual-key",
>     "ANTHROPIC_MODEL": "bedrock/claude-sonnet-5",
>     "ANTHROPIC_DEFAULT_OPUS_MODEL": "bedrock/claude-opus-4-8",
>     "ANTHROPIC_DEFAULT_SONNET_MODEL": "bedrock/claude-sonnet-5",
>     "ANTHROPIC_DEFAULT_HAIKU_MODEL": "bedrock/claude-haiku-4-5-20251001"
>   }
> }
> ```
>
> Remove any tier mapping for a model that you did not configure in Bifrost. Restart Claude Code after changing the file.
>
> Without discovery, Claude Code does not call the gateway model endpoint. Its /model picker shows its built-in choices, while the configured environment variables determine which Bifrost deployment each built-in tier uses.
>
> ### With gateway model discovery
>
> Add CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY to the same configuration:
>
> ```json theme={null}
> {
>   "env": {
>     "ANTHROPIC_BASE_URL": "https://gateway.example.com/anthropic",
>     "ANTHROPIC_AUTH_TOKEN": "your-bifrost-virtual-key",
>     "CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY": "1"
>   }
> }
> ```
>
