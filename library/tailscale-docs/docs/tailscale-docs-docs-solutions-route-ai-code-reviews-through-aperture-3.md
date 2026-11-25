---
title: "Route AI code reviews through Aperture: Permissions"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/route-ai-code-reviews-through-aperture.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Route AI code reviews through Aperture: Permissions."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-route-ai-code-reviews-through-aperture.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-route-ai-code-reviews-through-aperture-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-route-ai-code-reviews-through-aperture-4.md
---

# Route AI code reviews through Aperture

> Source: https://tailscale.com/docs/solutions/route-ai-code-reviews-through-aperture.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route AI code reviews through Aperture: Permissions.

## Permissions

The permissions block sets the minimum GitHub token permissions the workflow needs:

| Permission             | Purpose                                                                                                                                  |
| :--------------------- | :--------------------------------------------------------------------------------------------------------------------------------------- |
| id-token: write      | Required for workload identity federation. The Tailscale action uses it to request a GitHub OIDC token. Omit if you use an OAuth client. |
| pull-requests: write | Lets the Claude Code Action post review comments on the pull request.                                                                    |
| contents: read       | Lets the Claude Code Action read repository files for the review.                                                                        |

## Tailscale GitHub Action

The tailscale/github-action@v4 step creates an ephemeral node in your tailnet:

* tags: tag:ci assigns the tag that Aperture uses to identify and authorize the caller.
* ping: <aperture-hostname> waits up to three minutes for a connection to the Aperture gateway. The Claude Code step starts only after the connection is ready.

## Claude Code Action

The anthropics/claude-code-action@v1 step runs the AI code review:

* anthropic_api_key: "-" is a placeholder that satisfies the action's non-empty check. Aperture manages the real API key, so this value is never sent to Anthropic.
* ANTHROPIC_BASE_URL: "http://<aperture-hostname>" redirects all API calls to the Aperture gateway. MagicDNS resolves <aperture-hostname> to its Tailscale IP address.
* CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC: "1" prevents Claude Code from sending telemetry or update checks that would bypass Aperture and fail without direct internet access.

> Note:
>
> anthropic_api_key is a with: input (action parameter), while ANTHROPIC_BASE_URL and CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC are env: variables. This distinction matters because the action performs a truthy check on anthropic_api_key and refuses to start without it.

## Step 4: Verify the pipeline

After committing the workflow file, open a pull request with a small code change to confirm the integration works end-to-end. The workflow runs automatically and the Claude Code Action posts review comments on the PR.

## Check the GitHub Actions logs

Open the workflow run in your repository's Actions tab:

1. In the Connect to tailnet step, confirm the Tailscale action connected and the ping: <aperture-hostname> check succeeded.
2. In the Run Claude Code review step, confirm Claude Code received a response from Aperture. Find lines showing the API call to http://<aperture-hostname>.

## Check the Aperture admin dashboard

As an Aperture admin, open http://<aperture-hostname>/admin/logs from a device in your tailnet:

1. Find the request from your test PR. The request shows tag:ci as the caller identity.
2. Verify the logged model name, token count, and cost match what you expect.

If the request appears with the tag:ci identity, the integration is working. Every future pull request generates logged records in Aperture.
