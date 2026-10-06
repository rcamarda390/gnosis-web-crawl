---
title: "Security at Bifrost: StepSecurity"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/security.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Security at Bifrost: StepSecurity."
relates_to: ["bifrost-security", "bifrost-security-3"]
---

# Security at Bifrost

> Source: https://docs.getbifrost.ai/security.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security at Bifrost: StepSecurity.

## StepSecurity

[StepSecurity](https://www.stepsecurity.io/) automatically hardens GitHub Actions workflows by applying
security best practices across all CI/CD pipelines.

* Adds `permissions` blocks to workflows that are missing them
* Pins action versions to full SHAs where mutable tags were used
* Detects insecure patterns like unquoted interpolations and artifact poisoning risks

<Frame>
  <img src="https://mintcdn.com/bifrost/ReamY_BXNSxMGpnh/media/security/step-security.png?fit=max&auto=format&n=ReamY_BXNSxMGpnh&q=85&s=b5a4d98ff836111d81124aaee8b0cc4f" alt="StepSecurity automated security hardening applied to GitHub Actions workflows" width="2981" height="1746" data-path="media/security/step-security.png" />
</Frame>

## CODEOWNERS

Critical paths in the repository are protected by a `CODEOWNERS` file, ensuring that changes to
security-sensitive areas require review from designated maintainers before merging.

<Frame>
  <img src="https://mintcdn.com/bifrost/ReamY_BXNSxMGpnh/media/security/codeowners.png?fit=max&auto=format&n=ReamY_BXNSxMGpnh&q=85&s=c310b5e819e4415cf45b3295e98068bc" alt="CODEOWNERS file enforcing review gates on security-critical paths" width="5682" height="1640" data-path="media/security/codeowners.png" />
</Frame>

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
