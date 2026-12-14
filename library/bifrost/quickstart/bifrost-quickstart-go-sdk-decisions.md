---
title: "Decisions"
category: quickstart
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/quickstart/go-sdk/decisions.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Decisions."
relates_to:
  - by-subject/bifrost/quickstart/bifrost-quickstart-go-sdk-decisions-2.md
---

# Decisions

> Source: https://docs.getbifrost.ai/quickstart/go-sdk/decisions.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Decisions.

> Ask questions about some input and get typed answers with Bifrost Go SDK using client.DecisionRequest.

Use the Go SDK to get structured judgments - probabilities, choices, and rubric scores - from judgment models such as TypeSafe's jev family, OpenAI's gpt-6-luna, Cloudflare's Clef, Perplexity's deciders, Azure's Microsoft-Decision-1, or Databricks' ai\_decide.

Provider/model examples:

* TypeSafe: Provider: schemas.Typesafe, Model: "jev-1.13.0" (aliases: jev-latest, jev-preview)
* OpenAI: Provider: schemas.OpenAI, Model: "gpt-6-luna"
* OpenRouter: Provider: schemas.OpenRouter, Model: "~typesafe/jev-latest"
* Cloudflare: Provider: schemas.Cloudflare, Model: "clef-flash" (the key needs CloudflareKeyConfig.AccountID)
* Perplexity: Provider: schemas.Perplexity, Model: "pplx-decider-v1.1-27b" or "pplx-decider-v1-27b"
* Baseten: Provider: schemas.Baseten, Model: "decision-models/baseten-joey-2b-latest" (or baseten-elephant-9b-latest, baseten-mammoth-27b-latest)
* Gemini: Provider: schemas.Gemini, Model: "gemini-decision-1"
* Fireworks: Provider: schemas.Fireworks, Model: "accounts/fireworks/models/rune"
* Ollama: Provider: schemas.Ollama, Model: "nimble" (any pulled System One model)
* Azure: Provider: schemas.Azure, Model: "Microsoft-Decision-1" (a key alias maps it to your deployment)
* Databricks: Provider: schemas.Databricks, Model: "ai_decide" or a System One model such as "system.ai.openjev-qwen35-4b" or "system.ai.typesafeai-jev-1-14-0" (the key needs DatabricksKeyConfig.WorkspaceURL)
* Laya or Nimble: the name of your [custom provider](by-subject/bifrost/providers/bifrost-providers-self-hosted-decision-models.md), for example Provider: "laya", Model: "english"

See [Decisions](by-subject/bifrost/quickstart/bifrost-quickstart-gateway-decisions.md) for which providers read image parts.

## Basic Example

The account must serve keys for schemas.Typesafe - the OpenAI-only account from the setup guide returns "provider not supported" for this example. A minimal TypeSafe-capable account:

```go theme={null}
type MyAccount struct{}

func (a *MyAccount) GetConfiguredProviders() ([]schemas.ModelProvider, error) {
	return []schemas.ModelProvider{schemas.Typesafe}, nil
}

func (a *MyAccount) GetKeysForProvider(ctx context.Context, provider schemas.ModelProvider) ([]schemas.Key, error) {
	return []schemas.Key{
		{
			Value:  *schemas.NewSecretVar("env.TYPESAFE_API_KEY"),
			Models: []string{"*"},
			Weight: 1.0,
		},
	}, nil
}

func (a *MyAccount) GetConfigForProvider(provider schemas.ModelProvider) (*schemas.ProviderConfig, error) {
	return &schemas.ProviderConfig{}, nil
}
```
