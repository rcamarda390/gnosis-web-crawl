---
title: "GitHub Copilot: Setup & Configuration"
category: providers
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use GitHub Copilot: Setup & Configuration."
relates_to: ["bifrost-providers-supported-providers-github-copilot", "bifrost-providers-supported-providers-github-copilot-3"]
---

# GitHub Copilot

> Source: https://docs.getbifrost.ai/providers/supported-providers/github-copilot.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use GitHub Copilot: Setup & Configuration.

## Setup & Configuration

<Tabs>
  <Tab title="Web UI">
    1. Navigate to **Models** > **Model Providers**.
    2. Click **Add Provider** and choose **GitHub Copilot**.
    3. Leave **API Key** blank.
    4. Under **GitHub App Credentials**, fill in **App ID**, **Installation ID**, **Repository ID** and **Private Key**.
    5. Leave **GitHub Enterprise Domain** blank unless you run GitHub Enterprise.
    6. Click **Save**.

    Each field accepts an `env.` reference, so the private key can stay in your secret manager
    rather than in the database.
  </Tab>

  <Tab title="config.json">
    ```json theme={null}
    {
      "providers": {
        "github-copilot": {
          "keys": [
            {
              "name": "copilot-org",
              "models": ["*"],
              "weight": 1.0,
              "github_copilot_key_config": {
                "app_id": "env.GITHUB_COPILOT_APP_ID",
                "installation_id": "env.GITHUB_COPILOT_INSTALLATION_ID",
                "repository_id": "env.GITHUB_COPILOT_REPOSITORY_ID",
                "private_key": "env.GITHUB_COPILOT_PRIVATE_KEY"
              }
            }
          ]
        }
      }
    }
    ```

    For GitHub Enterprise, add `"github_domain": "acme.ghe.com"` to the same block. Bifrost
    then talks to your instance for the token exchange and refuses to fall back to the public
    Copilot host.
  </Tab>

  <Tab title="API">
    See [Create a key for a provider](https://docs.getbifrost.ai/api-reference/providers/create-a-key-for-a-provider).
  </Tab>

## Setup & Configuration (cont. 1)

  <Tab title="Go SDK">
    ```go theme={null}
    case schemas.GithubCopilot:
    	return []schemas.Key{
    		{
    			Name:   "copilot-org",
    			Models: []string{"*"},
    			Weight: 1.0,
    			GithubCopilotKeyConfig: &schemas.GithubCopilotKeyConfig{
    				AppID:          *schemas.NewSecretVar("env.GITHUB_COPILOT_APP_ID"),
    				InstallationID: *schemas.NewSecretVar("env.GITHUB_COPILOT_INSTALLATION_ID"),
    				RepositoryID:   *schemas.NewSecretVar("env.GITHUB_COPILOT_REPOSITORY_ID"),
    				PrivateKey:     *schemas.NewSecretVar("env.GITHUB_COPILOT_PRIVATE_KEY"),
    			},
    		},
    	}, nil
    ```
  </Tab>
</Tabs>

## Using a Copilot API token instead

If you already hold a Copilot API token, put it in `value` and leave
`github_copilot_key_config` out. Copilot tokens expire after roughly thirty minutes and
Bifrost cannot refresh one it did not mint, so this suits testing rather than a running
gateway.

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

<Warning>
  `base_url` is required with a token, and there is no safe default. A Copilot token does not
  carry its own host: paid plans are served from `api.individual`, `api.business` or
  `api.enterprise.githubcopilot.com`, and only the token exchange reveals which. Guessing
  would turn a Business token into a 401 that reads like a bad credential. The GitHub App mode
  needs no `base_url` because it learns the host from the exchange.
</Warning>

***

## 1. Chat Completions

Identical to [OpenAI Chat Completions](/providers/supported-providers/openai#1-chat-completions),
including tool calls, streaming and vision.

```bash theme={null}
curl -X POST http://localhost:8080/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "github-copilot/gpt-5.5",
    "messages": [{ "role": "user", "content": "Explain a Go channel in two sentences." }]
  }'
```

<Note>
  A long stream started within the last minute of a Copilot token's life can fail partway.
  Bifrost refreshes with a sixty second margin, which covers ordinary traffic; a very long
  agentic stream is the exposed case.
</Note>

***

## 2. Responses API

Converted through chat completions, so it works on every account regardless of whether your
plan exposes a native Responses endpoint.

***
