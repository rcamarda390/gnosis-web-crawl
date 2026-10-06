---
title: "Bifrost AI Gateway: MCP Gateway"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/overview.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Bifrost AI Gateway: MCP Gateway."
relates_to: ["bifrost-overview", "bifrost-overview-3"]
---

# Bifrost AI Gateway

> Source: https://docs.getbifrost.ai/overview.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Bifrost AI Gateway: MCP Gateway.

## MCP Gateway

Enable AI models to discover and execute external tools dynamically via the **Model Context Protocol**. Bifrost acts as both an MCP client and server, connecting to external tool servers and exposing tools to clients like Claude Desktop.

<CardGroup cols={2}>
  <Card title="Overview" icon="circle-info" href="/mcp/overview">
    Learn how Bifrost integrates MCP to transform static chat models into action-capable agents.
  </Card>

  <Card title="Tool Execution" icon="play" href="/mcp/tool-execution">
    Execute MCP tools with full control over approval, security validation, and conversation flow.
  </Card>

  <Card title="Agent Mode" icon="robot" href="/mcp/agent-mode">
    Autonomous tool execution with configurable auto-approval for trusted operations.
  </Card>

  <Card title="Code Mode" icon="code" href="/mcp/code-mode">
    Let AI write Python to orchestrate multiple tools - 50% less tokens, 40% lower latency.
  </Card>

  <Card title="MCP Authentication" icon="shield" href="/mcp/auth/overview">
    Five auth types — None, Headers, OAuth 2.0, Per-User OAuth, Per-User Headers. Lazy auth for per-user.
  </Card>

  <Card title="Bifrost as an MCP Gateway" icon="server" href="/mcp/overview#bifrost-as-an-mcp-gateway">
    Expose Bifrost itself as an MCP server so Claude Desktop, Cursor, and other MCP clients can use your configured tools.
  </Card>

  <Card title="Tool Hosting" icon="toolbox" href="/mcp/tool-hosting">
    Register custom tools directly in your application and expose them via MCP.
  </Card>
</CardGroup>

***

## Enterprise features

Advanced capabilities for teams running production AI systems at scale. Enterprise deployments include private networking, custom security controls, and governance features designed for enterprise-grade reliability.

<CardGroup cols={2}>
  <Card title="Guardrails" icon="road-barrier" href="/enterprise/guardrails">
    Content safety with AWS Bedrock Guardrails, Azure Content Safety, Google Model Armor, and Patronus AI for real-time protection.
  </Card>

  <Card title="Adaptive Load Balancing" icon="brain" href="/enterprise/adaptive-load-balancing">
    Predictive scaling with real-time health monitoring, automatically optimizing traffic across providers.
  </Card>

  <Card title="Clustering" icon="circle-nodes" href="/enterprise/clustering">
    High-availability with automatic service discovery, gossip-based sync, and zero-downtime deployments.
  </Card>

  <Card title="Identity Providers (Okta, Entra)" icon="shield-check" href="/enterprise/advanced-governance">
    OpenID Connect integration, user-level governance, team sync, and compliance frameworks.
  </Card>

  <Card title="Role-Based Access Control" icon="user-shield" href="/enterprise/rbac">
    Fine-grained permissions with custom roles controlling access across all Bifrost resources.
  </Card>

  <Card title="In-VPC Deployments" icon="cloud" href="/enterprise/invpc-deployments">
    Deploy within your private cloud infrastructure with VPC isolation and enhanced security controls.
  </Card>

  <Card title="Audit Logs" icon="scroll" href="/enterprise/audit-logs">
    Immutable audit trails for SOC 2, GDPR, HIPAA, and ISO 27001 compliance.
  </Card>

  <Card title="Datadog Connector" icon="dog" href="/features/observability/datadog">
    Native Datadog integration for APM traces, LLM Observability, and metrics.
  </Card>

  <Card title="Log Exports" icon="download" href="/enterprise/log-exports">
    Automated export of request logs and telemetry to storage systems and data lakes.
  </Card>
</CardGroup>

***
