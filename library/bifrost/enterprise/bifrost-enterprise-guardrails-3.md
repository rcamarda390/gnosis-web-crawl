---
title: "Overview: Guardrail Targets"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Overview: Guardrail Targets."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-2.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-guardrails-4.md
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Overview: Guardrail Targets.

## Guardrail Targets

Every rule has one execution target. Existing rules and rules that omit target default to llm.

| Target | Input phase | Output phase | Target-specific CEL variables |
| - | - | - | - |
| llm | Before the request reaches the model provider | After the model provider responds | model, provider, params, service_tier |
| mcp | Before the MCP tool executes; guardrails can inspect or redact its arguments | After the tool returns; guardrails can inspect or redact its result | mcp_client, mcp_tool, mcp_arguments |

Both targets also expose headers, virtual_key, customer, team, teams, user, and business_units. The identity variables hold IDs, not names: virtual_key is the virtual key's ID, and teams and business_units list the IDs of every team and business unit the request belongs to. A rule that compares one of them to a name never matches. The rule builder lets you pick each entity by name and writes its ID into the expression. Target-specific CEL variables are intentionally isolated: an MCP rule cannot reference model, and an LLM rule cannot reference mcp_tool.

service_tier is the tier the request asks for, such as auto, default, flex, priority, fast, or ultrafast, in Bifrost's naming (Anthropic's standard_only arrives as default). It is "" when the request sets no tier or has no tier concept, such as embeddings. Rules are selected before the provider call, so it reflects the requested tier, not the one the provider served.

## Architecture

The following diagram illustrates how Rules and Profiles work together for the LLM target. For tool execution, see MCP Guardrails.

```mermaid theme={null}
flowchart TB
    subgraph request_flow [Request Flow]
        Request[LLM Request] --> InputValidation[Input Validation]
        InputValidation --> LLMProvider[LLM Provider]
        LLMProvider --> OutputValidation[Output Validation]
        OutputValidation --> Response[Response]
    end

    subgraph rules [Guardrail Rules]
        Rule1[Rule: Block PII]
        Rule2[Rule: Content Filter]
        Rule3[Rule: Prompt Injection]
        Rule4[Rule: Credential Leakage]
        Rule5[Rule: AI Threat Detection]
        Rule6[Rule: Sensitive Data Protection]
    end

    subgraph profiles [Guardrail Profiles]
        Profile1[AWS Bedrock Profile]
        Profile2[Azure Content Safety Profile]
        Profile3[Patronus AI Profile]
        Profile4[Gray Swan Profile]
        Profile5[Secrets Detection Profile]
        Profile6[Custom Regex Profile]
        Profile7[CrowdStrike AIDR Profile]
        Profile8[Google Model Armor Profile]
        Profile9[Presidio Profile]
        Profile10[Azure AI Language PII Profile]
        Profile11[Prompt Guardrails Profile]
    end

    InputValidation --> Rule1
    InputValidation --> Rule3
    InputValidation --> Rule4
    InputValidation --> Rule5
    InputValidation --> Rule6
    OutputValidation --> Rule2

    Rule1 --> Profile6
    Rule1 --> Profile9
    Rule1 --> Profile10
    Rule2 --> Profile2
    Rule2 --> Profile3
    Rule3 --> Profile1
    Rule4 --> Profile5
    Rule5 --> Profile7
    Rule6 --> Profile8
    Rule2 --> Profile11
```

Flow Description:

## Architecture (cont. 1)

1. Incoming Request - LLM request arrives at Bifrost
2. Input Validation - Applicable rules evaluate the input using linked profiles
3. LLM Processing - If input passes, request is forwarded to the LLM provider
4. Output Validation - Response is evaluated by output rules using linked profiles
5. Response - Validated response is returned (or blocked/modified based on violations)
