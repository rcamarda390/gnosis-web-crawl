---
title: "Bifrost Enterprise Gateway"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/overview.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Bifrost Enterprise Gateway."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-overview-2.md
---

# Bifrost Enterprise Gateway

> Source: https://docs.getbifrost.ai/enterprise/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Bifrost Enterprise Gateway.

> Production-grade AI gateway for organizations running mission-critical AI workloads. Built on top of open-source Bifrost with high-availability clustering, fine-grained governance, audit-grade compliance, and managed deployment options.

Bifrost Enterprise builds on the open-source [Bifrost AI Gateway](by-subject/bifrost/general/bifrost-overview.md) with the reliability, security, and governance capabilities required to run AI in production at organizational scale. Every OSS feature ships in Enterprise - plus high-availability clustering, predictive load balancing, identity federation, role-based access control, audit-grade compliance logging, and private-network deployment options.

Bifrost Enterprise architecture

> [card] [Try Enterprise free](https://www.getmaxim.ai/bifrost/enterprise)
>
> Start a 14-day free trial. No credit card required.

> [card] [Book a demo](https://www.getmaxim.ai/book-a-demo)
>
> Walk through Enterprise capabilities with a Bifrost engineer.

## Built on open source

Bifrost Enterprise is a strict superset of the [open-source gateway](by-subject/bifrost/general/bifrost-overview.md). Every provider, integration, plugin, and SDK supported in OSS works identically in Enterprise - no migration, no re-integration, same config.json schema. Enterprise adds the capabilities organizations need at scale.

## 1. Observe & audit

Before anything else, make sure you can see traffic, exports, and incident-grade audit trails. Production trust starts with visibility.

> [card] [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md)
>
> Immutable, timestamped audit trails for every configuration change. SOC 2, GDPR, HIPAA, ISO 27001 friendly.

> [card] [Log Exports](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md)
>
> Automated export of request logs and telemetry to S3, GCS, BigQuery, and other data lakes.

> [card] [Datadog Connector](by-subject/bifrost/features/bifrost-features-observability-datadog.md)
>
> Native Datadog APM, LLM Observability, and metrics integration with full request tracing.

## 2. Identity

Federate user identity through your existing IdP so accounts, groups, and lifecycle state stay in sync.

> [card] [User Provisioning (OIDC)](by-subject/bifrost/enterprise/bifrost-enterprise-user-provisioning.md)
>
> OIDC login with directory-based user and group sync for lifecycle management.

### Connect your identity provider

> [card] [Okta](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-okta.md)
>
> OIDC login with Okta plus 24-hour background user sync.

> [card] [Microsoft Entra](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-entra.md)
>
> Azure AD / Entra ID with GCC High and DoD cloud support.

> [card] [Keycloak](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-keycloak.md)
>
> Self-hosted identity with OIDC login and Admin REST API backed sync.

> [card] [Zitadel](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-zitadel.md)
>
> Cloud-native identity with first-class user grants and project mapping.

> [card] [Google Workspace](by-subject/bifrost/enterprise/bifrost-enterprise-setting-up-google-workspace.md)
>
> Workspace directory federation with Application Default Credentials inheritance.

## 3. Safety

Apply content guardrails so unsafe input and output are caught before they reach your models or your users.

> [card] [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md)
>
> Content safety, PII detection, secrets detection, and redaction with native checks plus Presidio, Azure AI Language PII, AWS Bedrock Guardrails, Azure Content Safety, Google Model Armor, CrowdStrike AIDR, Gray Swan, and Patronus AI.

Out-of-the-box building blocks:

> [card] [Secrets detection](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-secrets-detection.md)
>
> Catch API keys, credentials, and tokens in prompts and completions before they leave your perimeter.

> [card] [Custom regex](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-custom-regex.md)
>
> Define organization-specific patterns for redaction or rejection.
