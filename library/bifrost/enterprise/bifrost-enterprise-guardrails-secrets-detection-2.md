---
title: "Secrets Detection: Supported Secret Types"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Secrets Detection: Supported Secret Types."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection-3.md
---

# Secrets Detection

> Source: https://docs.getbifrost.ai/enterprise/guardrails/secrets-detection.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Secrets Detection: Supported Secret Types.

## Supported Secret Types

The built-in rule set contains 222 Gitleaks default rules in this build. The coverage is broad, but the useful way to think about it is by credential family:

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

## Supported Secret Types (cont. 1)

> [accordion] Current rule IDs
>
> ```text theme={null}
> 1password-secret-key
> 1password-service-account-token
> adafruit-api-key
> adobe-client-id
> adobe-client-secret
> age-secret-key
> airtable-api-key
> airtable-personnal-access-token
> algolia-api-key
> alibaba-access-key-id
> alibaba-secret-key
> anthropic-admin-api-key
> anthropic-api-key
> artifactory-api-key
> artifactory-reference-token
> asana-client-id
> asana-client-secret
> atlassian-api-token
> authress-service-client-access-key
> aws-access-token
> aws-amazon-bedrock-api-key-long-lived
> aws-amazon-bedrock-api-key-short-lived
> azure-ad-client-secret
> beamer-api-token
> bitbucket-client-id
> bitbucket-client-secret
> bittrex-access-key
> bittrex-secret-key
> cisco-meraki-api-key
> clickhouse-cloud-api-secret-key
> clojars-api-token
> cloudflare-api-key
> cloudflare-global-api-key
> cloudflare-origin-ca-key
> codecov-access-token
> cohere-api-token
> coinbase-access-token
> confluent-access-token
> confluent-secret-key
> contentful-delivery-api-token
> curl-auth-header
> curl-auth-user
> databricks-api-token
> datadog-access-token
> defined-networking-api-token
> digitalocean-access-token
> digitalocean-pat
> digitalocean-refresh-token
> discord-api-token
> discord-client-id
> discord-client-secret
> doppler-api-token
> droneci-access-token
> dropbox-api-token
> dropbox-long-lived-api-token
> dropbox-short-lived-api-token
> duffel-api-token
> dynatrace-api-token
> easypost-api-token
> easypost-test-api-token
> etsy-access-token
> facebook-access-token
> facebook-page-access-token
> facebook-secret
> fastly-api-token
> finicity-api-token
> finicity-client-secret
> finnhub-access-token
> flickr-access-token
> flutterwave-encryption-key
> flutterwave-public-key
> flutterwave-secret-key
> flyio-access-token
> frameio-api-token
> freemius-secret-key
> freshbooks-access-token
> gcp-api-key
> generic-api-key
> github-app-token
> github-fine-grained-pat
> github-oauth
> github-pat
> github-refresh-token
