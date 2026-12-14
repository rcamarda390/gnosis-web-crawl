---
title: "GitHub Copilot: Setup & Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use GitHub Copilot: Setup & Configuration."
relates_to:
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-github-copilot.md
  - by-subject/bifrost/providers/bifrost-providers-supported-providers-github-copilot-3.md
---

# GitHub Copilot

> Source: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use GitHub Copilot: Setup & Configuration.

## Setup & Configuration

Create a fine-grained personal access token under GitHub Settings > Developer settings

> Fine-grained tokens, with the account permission Copilot Requests, from the account
> that holds the Copilot seat. Bifrost sends the PAT to Copilot directly, as the Copilot SDK does,
> and looks up the API host for your plan, so no base_url is needed.

> [!NOTE]
>
> Copilot accepts a PAT only when the organization that assigns the seat enables the Copilot
> CLI policy (organization Settings > Copilot > Policies). Without it, requests fail
> with a 403 that names the policy.

> [tab] Web UI
>
> 1. Navigate to Models > Model Providers.
> 2. Click Add Provider and choose GitHub Copilot.
> 3. On the Token tab, paste the token, or an env. reference to it.
> 4. Click Save.

> [tab] config.json
>
> ```json theme={null}
> {
>   "providers": {
>     "github-copilot": {
>       "keys": [
>         {
>           "name": "copilot",
>           "value": "env.GITHUB_COPILOT_API_KEY",
>           "models": ["*"],
>           "weight": 1.0
>         }
>       ]
>     }
>   }
> }
> ```

> [tab] API
>
> See [Create a key for a provider](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider.md).

> [tab] Go SDK
>
> ```go theme={null}
> case schemas.GithubCopilot:
> 	return []schemas.Key{
> 		{
> 			Name:   "copilot",
> 			Value:  *schemas.NewSecretVar("env.GITHUB_COPILOT_API_KEY"),
> 			Models: []string{"*"},
> 			Weight: 1.0,
> 		},
> 	}, nil
> ```

## Using a Copilot API token instead

If you already hold a Copilot API token, put it in value. Copilot tokens expire after
roughly thirty minutes and Bifrost cannot refresh one it did not mint, so this suits testing
rather than a running gateway.

```json theme={null}
{
  "providers": {
    "github-copilot": {
      "network_config": { "base_url": "https://api.business.githubcopilot.com" },
      "keys": [{ "name": "copilot-token", "value": "env.GITHUB_COPILOT_API_KEY", "models": ["*"], "weight": 1.0 }]
    }
  }
}
```

> [!WARNING]
>
> base_url is required with a Copilot API token, and there is no safe default. The token does
> not carry its own host: paid plans are served from api.individual, api.business or
> api.enterprise.githubcopilot.com, and only GitHub knows which one an account is on. Guessing
> would turn a Business token into a 401 that reads like a bad credential. A personal access
> token or a sign-in token needs no base_url, because Bifrost asks GitHub for the account's
> host: a personal access token through the account's Copilot plan lookup, a sign-in or OAuth
> token through the token exchange.

## Signing in with GitHub

Instead of creating a token yourself, you can sign in as a GitHub user with a Copilot seat
from the Bifrost UI. Bifrost runs GitHub's device flow and puts the resulting token in the
key, where it works like any pasted GitHub token. Usage bills to that user's seat.

1. In Models > Model Providers > GitHub Copilot, add a key or open an existing one.
2. Click Sign in with GitHub. Bifrost shows a code; open github.com/login/device, enter it, and approve.
3. Once the form shows Signed in as @you, the token is in the key's token field. Click Save.

The token is stored as the key's value, encrypted at rest when an encryption key is
configured. That GitHub token does not expire; Bifrost exchanges it for short-lived Copilot
tokens and refreshes those automatically, so the key keeps working with no action from you.
To revoke it, go to GitHub Settings > Applications > Authorized GitHub Apps.
Signing in again replaces the key's token.
