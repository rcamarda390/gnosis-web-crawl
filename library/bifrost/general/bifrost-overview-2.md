---
title: "Bifrost AI Gateway: MCP Gateway"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/overview.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Bifrost AI Gateway: MCP Gateway."
relates_to:
  - by-subject/bifrost/general/bifrost-overview.md
  - by-subject/bifrost/general/bifrost-overview-3.md
---

# Bifrost AI Gateway

> Source: https://docs.getbifrost.ai/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Bifrost AI Gateway: MCP Gateway.

## MCP Gateway

Enable AI models to discover and execute external tools dynamically via the Model Context Protocol. Bifrost acts as both an MCP client and server, connecting to external tool servers and exposing tools to clients like Claude Desktop.

> [card] [Overview](by-subject/bifrost/mcp/bifrost-mcp-overview.md)
>
> Learn how Bifrost integrates MCP to transform static chat models into action-capable agents.

> [card] [Tool Execution](by-subject/bifrost/mcp/bifrost-mcp-tool-execution.md)
>
> Execute MCP tools with full control over approval, security validation, and conversation flow.

> [card] [Agent Mode](by-subject/bifrost/mcp/bifrost-mcp-agent-mode.md)
>
> Autonomous tool execution with configurable auto-approval for trusted operations.

> [card] [Code Mode](by-subject/bifrost/mcp/bifrost-mcp-code-mode.md)
>
> Let AI write Python to orchestrate multiple tools - 50% less tokens, 40% lower latency.

> [card] [MCP Authentication](by-subject/bifrost/mcp/bifrost-mcp-auth-overview.md)
>
> Five auth types — None, Headers, OAuth 2.0, Per-User OAuth, Per-User Headers. Lazy auth for per-user.

> [card] [Bifrost as an MCP Gateway](by-subject/bifrost/mcp/bifrost-mcp-overview.md)
>
> Expose Bifrost itself as an MCP server so Claude Desktop, Cursor, and other MCP clients can use your configured tools.

> [card] [Tool Hosting](by-subject/bifrost/mcp/bifrost-mcp-tool-hosting.md)
>
> Register custom tools directly in your application and expose them via MCP.

## Enterprise features

Advanced capabilities for teams running production AI systems at scale. Enterprise deployments include private networking, custom security controls, and governance features designed for enterprise-grade reliability.

> [card] [Guardrails](by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md)
>
> Content safety with AWS Bedrock Guardrails, Azure Content Safety, Google Model Armor, and Patronus AI for real-time protection.

> [card] [Adaptive Routing](by-subject/bifrost/enterprise/bifrost-enterprise-adaptive-routing-overview.md)
>
> Routes each request to the healthiest provider and key, holds back keys a provider refuses, and shows what it did and why.

> [card] [Clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md)
>
> High-availability with automatic service discovery, gossip-based sync, and zero-downtime deployments.

> [card] [Identity Providers (Okta, Entra)](by-subject/bifrost/enterprise/bifrost-enterprise-advanced-governance.md)
>
> OpenID Connect integration, user-level governance, team sync, and compliance frameworks.

> [card] [Role-Based Access Control](by-subject/bifrost/enterprise/bifrost-enterprise-rbac.md)
>
> Fine-grained permissions with custom roles controlling access across all Bifrost resources.

> [card] [In-VPC Deployments](by-subject/bifrost/enterprise/bifrost-enterprise-invpc-deployments.md)
>
> Deploy within your private cloud infrastructure with VPC isolation and enhanced security controls.

> [card] [Audit Logs](by-subject/bifrost/enterprise/bifrost-enterprise-audit-logs.md)
>
> Immutable audit trails for SOC 2, GDPR, HIPAA, and ISO 27001 compliance.

> [card] [Datadog Connector](by-subject/bifrost/features/bifrost-features-observability-datadog.md)
>
> Native Datadog integration for APM traces, LLM Observability, and metrics.

> [card] [Log Exports](by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md)
>
> Automated export of request logs and telemetry to storage systems and data lakes.
