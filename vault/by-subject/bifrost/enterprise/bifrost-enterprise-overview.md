---
title: "Bifrost Enterprise Gateway"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost Enterprise Gateway."
relates_to: ["bifrost-enterprise-overview-2"]
---

# Bifrost Enterprise Gateway

> Source: https://docs.getbifrost.ai/enterprise/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost Enterprise Gateway.

> Production-grade AI gateway for organizations running mission-critical AI workloads. Built on top of open-source Bifrost with high-availability clustering, fine-grained governance, audit-grade compliance, and managed deployment options.

Bifrost Enterprise builds on the open-source [Bifrost AI Gateway](/overview) with the reliability, security, and governance capabilities required to run AI in production at organizational scale. Every OSS feature ships in Enterprise - plus high-availability clustering, predictive load balancing, identity federation, role-based access control, audit-grade compliance logging, and private-network deployment options.

<Frame>
  <img src="https://mintcdn.com/bifrost/NHr1AFY53gy46fQt/media/architecture.png?fit=max&auto=format&n=NHr1AFY53gy46fQt&q=85&s=2cf4d17eddbb8539ee74dfd908c76cbb" alt="Bifrost Enterprise architecture" width="100%" data-path="media/architecture.png" />
</Frame>

<CardGroup cols={2}>
  <Card title="Try Enterprise free" icon="rocket" href="https://www.getmaxim.ai/bifrost/enterprise">
    Start a 14-day free trial. No credit card required.
  </Card>

  <Card title="Book a demo" icon="calendar" href="https://www.getmaxim.ai/bifrost/book-a-demo">
    Walk through Enterprise capabilities with a Bifrost engineer.
  </Card>
</CardGroup>

## Built on open source

Bifrost Enterprise is a strict superset of the [open-source gateway](/overview). Every provider, integration, plugin, and SDK supported in OSS works identically in Enterprise - no migration, no re-integration, same `config.json` schema. Enterprise adds the capabilities organizations need at scale.

***

## 1. Observe & audit

Before anything else, make sure you can see traffic, exports, and incident-grade audit trails. Production trust starts with visibility.

<CardGroup cols={2}>
  <Card title="Audit Logs" icon="scroll" href="/enterprise/audit-logs">
    Immutable, timestamped audit trails for every configuration change. SOC 2, GDPR, HIPAA, ISO 27001 friendly.
  </Card>

  <Card title="Log Exports" icon="download" href="/enterprise/log-exports">
    Automated export of request logs and telemetry to S3, GCS, BigQuery, and other data lakes.
  </Card>

  <Card title="Datadog Connector" icon="dog" href="/features/observability/datadog">
    Native Datadog APM, LLM Observability, and metrics integration with full request tracing.
  </Card>
</CardGroup>

***

## 2. Identity

Federate user identity through your existing IdP so accounts, groups, and lifecycle state stay in sync.

<Card title="User Provisioning (OIDC)" icon="users" href="/enterprise/user-provisioning">
  OIDC login with directory-based user and group sync for lifecycle management.
</Card>

### Connect your identity provider

<CardGroup cols={3}>
  <Card title="Okta" icon="key" href="/enterprise/setting-up-okta">
    OIDC login with Okta plus 24-hour background user sync.
  </Card>

  <Card title="Microsoft Entra" icon="microsoft" href="/enterprise/setting-up-entra">
    Azure AD / Entra ID with GCC High and DoD cloud support.
  </Card>

  <Card title="Keycloak" icon="lock" href="/enterprise/setting-up-keycloak">
    Self-hosted identity with OIDC login and Admin REST API backed sync.
  </Card>

  <Card title="Zitadel" icon="z" href="/enterprise/setting-up-zitadel">
    Cloud-native identity with first-class user grants and project mapping.
  </Card>

  <Card title="Google Workspace" icon="google" href="/enterprise/setting-up-google-workspace">
    Workspace directory federation with Application Default Credentials inheritance.
  </Card>
</CardGroup>

***
