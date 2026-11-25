---
title: "Aperture CLI: Claude Code"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture CLI: Claude Code."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-cli-4.md
---

# Aperture CLI

> Source: https://tailscale.com/docs/aperture/cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture CLI: Claude Code.

## Claude Code

[Claude Code][xt-claude-code] is Anthropic's terminal coding agent for Claude models. For setup instructions, refer to [use Claude Code with Aperture][docs-use-claude-code].

* Binary: claude
* Provider types: [Anthropic API][docs-use-anthropic], [AWS Bedrock][docs-use-amazon-bedrock], [Google Vertex][docs-use-geap]
* Install: curl -fsSL https://claude.ai/install.sh | bash
* Full-auto flag: --dangerously-skip-permissions

The Aperture CLI sets the following environment variables based on the selected provider type:

| Provider type | Environment variables                                                                                                                                                                |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Anthropic API | ANTHROPIC_BASE_URL, ANTHROPIC_AUTH_TOKEN, ANTHROPIC_MODEL (when you select a model)                                                                                            |
| AWS Bedrock   | ANTHROPIC_BEDROCK_BASE_URL, CLAUDE_CODE_USE_BEDROCK, CLAUDE_CODE_SKIP_BEDROCK_AUTH                                                                                             |
| Google Vertex | CLOUD_ML_REGION, CLAUDE_CODE_USE_VERTEX, CLAUDE_CODE_SKIP_VERTEX_AUTH, ANTHROPIC_VERTEX_PROJECT_ID, ANTHROPIC_VERTEX_BASE_URL, ANTHROPIC_MODEL (when you select a model) |

For the Anthropic API back end, the Aperture CLI sets ANTHROPIC_AUTH_TOKEN to "-" (a placeholder dash). Aperture handles authentication, so Claude Code does not need a real API key.

For the Google Vertex back end, the Aperture CLI sets CLOUD_ML_REGION and ANTHROPIC_VERTEX_PROJECT_ID to placeholder values (_aperture_auto_vertex_region_ and _aperture_auto_vertex_project_id_). The Aperture gateway resolves these values to the actual region and project ID at request time.

## Claude Code (cont. 1)

When you select a specific model, the Aperture CLI sets ANTHROPIC_MODEL with the provider prefix stripped (for example, anthropic/claude-sonnet-5-5 becomes claude-sonnet-5-5). This applies to the Anthropic API and Google Vertex back ends.

For the AWS Bedrock back end only, the Aperture CLI also sets model-tier variables (ANTHROPIC_DEFAULT_OPUS_MODEL, ANTHROPIC_DEFAULT_SONNET_MODEL, ANTHROPIC_DEFAULT_HAIKU_MODEL) derived from the provider's model list by matching model names containing "opus", "sonnet", or "haiku". The Aperture CLI does not set these variables for the Anthropic API or Google Vertex back ends.
