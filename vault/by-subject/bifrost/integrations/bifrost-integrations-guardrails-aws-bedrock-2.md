---
title: "AWS Bedrock Guardrails: Supported AWS Regions"
category: integrations
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/integrations/guardrails/aws-bedrock.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use AWS Bedrock Guardrails: Supported AWS Regions."
relates_to: ["bifrost-integrations-guardrails-aws-bedrock"]
---

# AWS Bedrock Guardrails

> Source: https://docs.getbifrost.ai/integrations/guardrails/aws-bedrock.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use AWS Bedrock Guardrails: Supported AWS Regions.

## Supported AWS Regions

The following regions support Amazon Bedrock Guardrails. Availability of individual guardrail policies and safeguard tiers can vary by region; refer to the [AWS documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-tiers.html) for the current service matrix.

| Region Code | Region Name |
| - | - |
| `us-east-1` | US East (N. Virginia) |
| `us-east-2` | US East (Ohio) |
| `us-west-1` | US West (N. California) |
| `us-west-2` | US West (Oregon) |
| `ca-central-1` | Canada (Central) |
| `eu-central-1` | Europe (Frankfurt) |
| `eu-north-1` | Europe (Stockholm) |
| `eu-south-1` | Europe (Milan) |
| `eu-south-2` | Europe (Spain) |
| `eu-west-1` | Europe (Ireland) |
| `eu-west-2` | Europe (London) |
| `eu-west-3` | Europe (Paris) |
| `ap-east-2` | Asia Pacific (Taipei) |
| `ap-northeast-1` | Asia Pacific (Tokyo) |
| `ap-northeast-2` | Asia Pacific (Seoul) |
| `ap-south-1` | Asia Pacific (Mumbai) |
| `ap-southeast-1` | Asia Pacific (Singapore) |
| `ap-southeast-2` | Asia Pacific (Sydney) |
| `ap-southeast-3` | Asia Pacific (Jakarta) |
| `ap-southeast-4` | Asia Pacific (Melbourne) |
| `ap-southeast-5` | Asia Pacific (Malaysia) |
| `ap-southeast-7` | Asia Pacific (Thailand) |
| `me-central-1` | Middle East (UAE) |
| `il-central-1` | Israel (Tel Aviv) |
| `us-gov-west-1` | AWS GovCloud (US-West) |

## Supported Content Types

* Text content
* Images (PNG, JPEG formats)

When `images_enabled` is enabled, Bifrost extracts supported image blocks from Chat and Responses traffic and sends them to Bedrock. File and PDF attachments are not sent.

## Usage Metrics Returned

Bedrock guardrails return detailed usage metrics for cost tracking and monitoring:

| Metric | Description |
| - | - |
| `content_policy_units` | Units consumed by content policy evaluation |
| `contextual_grounding_policy_units` | Units for grounding checks |
| `sensitive_information_policy_units` | Units for PII detection |
| `topic_policy_units` | Units for topic filtering |
| `word_policy_units` | Units for word filtering |
| `automated_reasoning_policy_units` | Units for reasoning checks |
| `content_policy_image_units` | Units for image content analysis |

## Supported PII Types

* Personal identifiers (SSN, passport, driver's license)
* Financial information (credit cards, bank accounts)
* Contact information (email, phone, address)
* Medical information (health records, insurance)
* Device identifiers (IP addresses, MAC addresses)

For provider comparison and information on configuring guardrail rules and profiles, see [Guardrails](/enterprise/guardrails).

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
