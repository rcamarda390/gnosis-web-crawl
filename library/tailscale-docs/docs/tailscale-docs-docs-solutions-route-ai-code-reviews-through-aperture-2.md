---
title: "Route AI code reviews through Aperture: Grant model access"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/route-ai-code-reviews-through-aperture.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Route AI code reviews through Aperture: Grant model access."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-route-ai-code-reviews-through-aperture.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-route-ai-code-reviews-through-aperture-3.md
---

# Route AI code reviews through Aperture

> Source: https://tailscale.com/docs/solutions/route-ai-code-reviews-through-aperture.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Route AI code reviews through Aperture: Grant model access.

## Grant model access

CI runners also need an Aperture grant that authorizes them to use specific models. Add the following grant to the tailnet policy file:

```json
{
  "grants": [
    {
      "src": ["tag:ci"],
      "dst": ["<aperture-hostname>"],
      "app": {
        "tailscale.com/cap/aperture": [
          { "role": "user" },
          { "models": "anthropic/**" }
        ]
      }
    }
  ]
}
```

The models pattern anthropic/** lets the CI runner access all Anthropic models. Adjust the pattern to restrict CI runners to specific models, such as anthropic/claude-sonnet-5-5.

> Warning:
>
> The grant must include both a role entry and a models entry. Without role, Aperture returns HTTP 403 even if the models pattern matches.

You can combine network access and model access into a single grant:

```json
{
  "grants": [
    {
      "src": ["tag:ci"],
      "dst": ["<aperture-hostname>"],
      "ip": ["tcp:80"],
      "app": {
        "tailscale.com/cap/aperture": [
          { "role": "user" },
          { "models": "anthropic/**" }
        ]
      }
    }
  ]
}
```

Save the tailnet policy file. The rules take effect immediately.

## Step 2: Set up Tailscale authentication for GitHub Actions

The Tailscale GitHub Action needs credentials to join your tailnet as an ephemeral node.

### Workload identity federation (recommended)

Workload identity federation uses GitHub's OIDC tokens to authenticate, eliminating secrets that can expire or leak.

1. Create a [federated identity][docs-workload-identity-federation] in the Tailscale admin console. Set the issuer to GitHub Actions and configure the subject claim to match your repository. Assign the auth_keys scope and the tag:ci tag.
2. Copy the Client ID and Audience values.
3. In your GitHub repository, create two [repository secrets][xt-gh-secrets]:
   * TS_OAUTH_CLIENT_ID: your federated identity Client ID.
   * TS_AUDIENCE: your federated identity Audience.

Workload identity federation requires the id-token: write permission in your GitHub Actions workflow, which you add in Step 3.

### OAuth client

If your organization does not use workload identity federation, create an [OAuth client][docs-oauth-clients] instead.

1. Create an [OAuth client][docs-oauth-clients] in the admin console with the auth_keys scope and the tag:ci tag.
2. Copy the Client ID and Client secret.
3. In your GitHub repository, create two repository secrets:
   * TS_OAUTH_CLIENT_ID: your OAuth Client ID.
   * TS_OAUTH_SECRET: your OAuth Client secret.

For detailed instructions on either option, refer to the [Tailscale GitHub Action documentation][docs-tailscale-github-action].

## Step 3: Configure the GitHub Actions workflow

With access controls and authentication in place, configure your workflow to connect to the tailnet and route Claude Code requests through Aperture.

Create or update a workflow file (for example, .github/workflows/code-review.yml) with the following content. This example uses workload identity federation. If you use an OAuth client, replace audience with oauth-secret and reference secrets.TS_OAUTH_SECRET.

```yaml
name: AI code review
on:
  pull_request:

permissions:
  id-token: write
  pull-requests: write
  contents: read

jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Connect to tailnet
        uses: tailscale/github-action@v4
        with:
          oauth-client-id: ${{ secrets.TS_OAUTH_CLIENT_ID }}
          audience: ${{ secrets.TS_AUDIENCE }}
          tags: tag:ci
          ping: <aperture-hostname>

      - name: Run Claude Code review
        uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: "-"
        env:
          ANTHROPIC_BASE_URL: "http://ai"
          CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC: "1"
```
