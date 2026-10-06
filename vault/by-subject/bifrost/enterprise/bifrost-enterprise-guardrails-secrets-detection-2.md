---
title: "Secrets Detection: Supported Secret Types"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Secrets Detection: Supported Secret Types."
relates_to: ["bifrost-enterprise-guardrails-secrets-detection", "bifrost-enterprise-guardrails-secrets-detection-3"]
---

# Secrets Detection

> Source: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Secrets Detection: Supported Secret Types.

## Supported Secret Types

The built-in rule set contains **222 Gitleaks default rules** in this build. The coverage is broad, but the useful way to think about it is by credential family:

| Family | Examples |
| - | - |
| Cloud provider credentials | AWS access keys and Bedrock API keys, Azure AD client secrets, GCP API keys, Alibaba Cloud keys, Yandex Cloud tokens, DigitalOcean tokens, Cloudflare keys |
| Source control and DevOps tokens | GitHub PATs/OAuth/App tokens, GitLab tokens, Bitbucket credentials, Atlassian tokens, Codecov, Drone CI, Travis CI, Harness, Sourcegraph |
| Package and artifact registry tokens | npm, PyPI, RubyGems, NuGet, Clojars, JFrog, Artifactory |
| AI and LLM provider keys | OpenAI, Anthropic, Cohere, Hugging Face, Perplexity, PrivateAI |
| Data, analytics, and monitoring keys | Databricks, Datadog, Dynatrace, Grafana, New Relic, Sentry, Sumo Logic, ClickHouse, Confluent, Algolia, Looker |
| Collaboration and messaging credentials | Slack tokens and webhooks, Discord tokens, Microsoft Teams webhooks, Telegram bot tokens, Mattermost, Gitter |
| Payments, finance, and commerce keys | Stripe, Square, Plaid, Coinbase, Kraken, KuCoin, Bittrex, Flutterwave, GoCardless, Shopify, Etsy |
| CRM, marketing, and support keys | HubSpot, Intercom, Zendesk, Mailchimp, Mailgun, SendGrid, Sendinblue, Contentful, Typeform |
| Infrastructure and secret material | HashiCorp Vault tokens, Terraform Cloud tokens, Kubernetes Secret YAML, OpenShift tokens, private keys, PKCS#12 files, Age secret keys, 1Password service account tokens, Doppler tokens |
| Generic credential patterns | Generic API keys, JWTs, base64 JWTs, curl authorization headers, curl basic auth user strings |
