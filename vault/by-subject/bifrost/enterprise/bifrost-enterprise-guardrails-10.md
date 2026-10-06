---
title: "Overview: Creating Profiles (cont. 2)"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/guardrails.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Overview: Creating Profiles (cont. 2)."
relates_to: ["bifrost-enterprise-guardrails", "bifrost-enterprise-guardrails-9", "bifrost-enterprise-guardrails-11"]
---

# Overview

> Source: https://docs.getbifrost.ai/enterprise/guardrails.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Overview: Creating Profiles (cont. 2).

## Creating Profiles (cont. 2)

  <Tab title="config.json">
    ```json theme={null}
    {
      "guardrails_config": {
        "guardrail_providers": [
            {
              "id": 1,
              "provider_name": "secrets",
              "policy_name": "Block Leaked Credentials",
              "enabled": true,
              "config": {
                "ignored_secret_keywords": ["example", "dummy"]
              }
            },
            {
              "id": 2,
              "provider_name": "regex",
              "policy_name": "PII Detection",
              "enabled": true,
              "config": {
                "patterns": [
                  { "pattern": "\\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\\.[A-Z]{2,}\\b", "description": "Email address", "flags": "i" },
                  { "pattern": "\\b\\d{3}-\\d{2}-\\d{4}\\b", "description": "US Social Security Number" }
                ]
              }
            },
            {
              "id": 3,
              "provider_name": "bedrock",
              "policy_name": "PII Detection Profile",
              "enabled": true,
              "config": {
                "access_key": "env.AWS_ACCESS_KEY_ID",
                "secret_key": "env.AWS_SECRET_ACCESS_KEY",
                "guardrail_arn": "arn:aws:bedrock:us-east-1:123456789:guardrail/abc123",
                "guardrail_version": "1",
                "region": "us-east-1"
              }
            },
            {
              "id": 4,
              "provider_name": "azure",
              "policy_name": "Content Safety Profile",
              "enabled": true,
              "config": {
                "endpoint": "https://your-resource.cognitiveservices.azure.com/",
                "api_key": "env.AZURE_CONTENT_SAFETY_API_KEY",
                "analyze_enabled": true,
                "analyze_severity_threshold": "medium",
                "jailbreak_shield_enabled": true,
                "indirect_attack_shield_enabled": true
              }
            },
            {
              "id": 5,
              "provider_name": "model-armor",
              "policy_name": "Google Model Armor Production",
              "enabled": true,
              "timeout": 30,
              "config": {
                "auth_type": "default_credential",
                "project_id": "env.GCP_PROJECT_ID",
                "location": "env.GCP_LOCATION",
                "template_id": "env.GMA_TEMPLATE_ID"
              }
            },
            {
              "id": 6,
              "provider_name": "crowdstrike-aidr",
              "policy_name": "CrowdStrike AIDR Production",
              "enabled": true,
              "timeout": 30,
              "config": {
                "api_key": "env.CS_AIDR_TOKEN",
                "base_url": "env.CS_AIDR_BASE_URL",
                "app_id": "bifrost-production",
                "collector_instance_id": "prod-us-east-1"
              }
            },
            {
              "id": 7,
              "provider_name": "grayswan",
              "policy_name": "Custom Safety Rules",
              "enabled": true,
              "config": {
                "api_key": "env.GRAYSWAN_API_KEY",
                "policy_id": "YOUR_GRAYSWAN_POLICY_ID",
                "violation_threshold": 0.5,
                "reasoning_mode": "hybrid",
                "rules": {
                  "no_pii": "Do not allow personally identifiable information",
                  "professional_tone": "Ensure responses maintain a professional tone"
                }
              }
            },
            {
              "id": 8,
              "provider_name": "patronus-ai",
              "policy_name": "Patronus Quality Checks",
              "enabled": true,
              "config": {
                "api_key": "env.PATRONUS_API_KEY",
                "base_url": "https://api.patronus.ai",
                "evaluators": [
                  {
                    "evaluator": "pii",
                    "explain_strategy": "on-fail"
                  },
                  {
                    "evaluator": "judge",
                    "criteria": "patronus:is-concise",
                    "explain_strategy": "on-fail"
                  }
                ],
                "capture": "none"
              }
            }
          ]
        }
      }
    ```
