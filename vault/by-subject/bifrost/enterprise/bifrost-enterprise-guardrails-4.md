---
title: "Overview: Architecture"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Architecture."
relates_to: ["bifrost-enterprise-guardrails", "bifrost-enterprise-guardrails-3", "bifrost-enterprise-guardrails-5"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Architecture.

## Architecture

The following diagram illustrates how Rules and Profiles work together for the LLM target. For tool execution, see [MCP Guardrails](#mcp-guardrails).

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

**Flow Description:**

## Architecture (cont. 1)

1. **Incoming Request** - LLM request arrives at Bifrost
2. **Input Validation** - Applicable rules evaluate the input using linked profiles
3. **LLM Processing** - If input passes, request is forwarded to the LLM provider
4. **Output Validation** - Response is evaluated by output rules using linked profiles
5. **Response** - Validated response is returned (or blocked/modified based on violations)

***

## MCP Guardrails

MCP guardrails protect the actual tool-execution boundary, not merely the tool call proposed by an LLM.

After the rule's CEL expression matches, Bifrost applies the selected phase:

| Apply on | Flow |
| - | - |
| **Before tool call** (`input`) | Inspect arguments → allow or redact and execute; **block → stop before execution** |
| **After tool result** (`output`) | Execute tool → inspect a successful text-bearing result → allow or redact and return; **block → do not return the result** |
| **Both** (`both`) | Run the input flow; if allowed, execute the tool and run the output flow. A block at either boundary stops processing |

<Frame>
  <img src="https://mintcdn.com/bifrost/sAgq1f-CvqPiBzTB/media/guardrails/ui-mcp-guardrail-rule.png?fit=max&auto=format&n=sAgq1f-CvqPiBzTB&q=85&s=c691bb11f77b9e0f2f5e35b2cb63323a" alt="MCP guardrail rule editor showing the MCP target, before and after execution phases, a linked profile, and MCP client and tool conditions" width="2986" height="1690" data-path="media/guardrails/ui-mcp-guardrail-rule.png" />
</Frame>
