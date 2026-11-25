---
title: "Route AI code reviews through Aperture"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/route-ai-code-reviews-through-aperture.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Route AI code reviews through Aperture."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-route-ai-code-reviews-through-aperture-2.md
---

# Route AI code reviews through Aperture

> Source: https://tailscale.com/docs/solutions/route-ai-code-reviews-through-aperture.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route AI code reviews through Aperture.

Last validated Sep 28, 2026

AI-powered code reviews generate API calls from every pull request, and each call needs an API key. When those keys live in GitHub secrets spread across repositories, you lose visibility into which team or workflow is spending what, and a single leaked key exposes your entire AI budget. Revoking or rotating keys means touching every repository that uses one.

In this guide, you route [Claude Code GitHub Action][xt-claude-code-action] requests through [Aperture by Tailscale][docs-aperture] so that CI runners authenticate with their Tailscale identity instead of individual API keys. Every AI code review request flows through Aperture, where it is logged with the caller's identity, charged against a central budget, and forwarded to Anthropic using a single API key that never leaves the Aperture gateway.

You configure three things: a tailnet policy file rule, an Aperture grant, and a GitHub Actions workflow.

## How it works

The request flow works like this:

1. The [Tailscale GitHub Action][docs-tailscale-github-action] runs at the start of your workflow and creates an ephemeral node tagged tag:ci in your tailnet.
2. The [Claude Code Action][xt-claude-code-action] starts a code review. Because the workflow sets ANTHROPIC_BASE_URL to http://<aperture-hostname>, every API call goes to the Aperture gateway instead of directly to Anthropic.
3. Aperture receives the request, identifies the caller as tag:ci using [Tailscale's WhoIs API][docs-how-aperture-works], checks the grant, and forwards the request to Anthropic with the centrally managed API key.
4. Aperture logs the request with the caller's identity, model, token count, and cost. The response flows back to the runner.

This approach removes API keys from GitHub secrets and the runner environment. The runner authenticates through its Tailscale identity alone, and Aperture injects the Anthropic API key when forwarding requests.

Because all traffic between the runner and Aperture travels over your tailnet, it is encrypted with WireGuard. The http:// URL is safe because the underlying transport is already encrypted.

This guide uses a centrally managed API key. To have each runner forward its own provider credential instead, configure the Anthropic provider in [passthrough mode][docs-use-passthrough-mode].

## Prerequisites

* An [Aperture gateway][docs-get-started] with an Anthropic provider configured and at least one Anthropic model enabled.
* A Tailscale account with [Owner, Admin, or Network admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) permissions.
* A GitHub repository with GitHub Actions enabled and admin access to create repository secrets.
* Familiarity with [GitHub Actions workflow syntax][xt-gh-workflow-syntax], [Tailscale tags][docs-tags], and [tailnet policy file grants][docs-grants].

\[Missing snippet: aperture\_tls\_warning.mdx]

## Step 1: Create a CI tag and grant access to Aperture

Before your CI runners can reach Aperture, define a tag for them, allow that tag to connect to the Aperture device, and grant it permission to use models.

## Define the tag

Open the [Access controls](https://console.tailscale.com/admin/acls/file) page in the admin console. In the tagOwners section, add tag:ci if it does not already exist:

```json
"tagOwners": {
  "tag:ci": []
}
```

An empty owner list means [Owners, Admins, and Network admins](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) can apply the tag. The Tailscale GitHub Action applies this tag automatically when it creates its ephemeral node.

## Allow network access

In the same tailnet policy file, add a grant that lets tag:ci devices reach the Aperture device on port 80:

```json
{
  "grants": [
    {
      "src": ["tag:ci"],
      "dst": ["ai"],
      "ip": ["tcp:80"]
    }
  ]
}
```

Replace "<aperture-hostname>" with the hostname or Tailscale IP address of your Aperture device if it differs from the default.
