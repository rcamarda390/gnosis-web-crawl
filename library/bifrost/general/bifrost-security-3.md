---
title: "Security at Bifrost: Code Analysis - CodeQL"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/security.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Security at Bifrost: Code Analysis - CodeQL."
relates_to:
  - by-subject/bifrost/general/bifrost-security.md
  - by-subject/bifrost/general/bifrost-security-2.md
---

# Security at Bifrost

> Source: https://docs.getbifrost.ai/security.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security at Bifrost: Code Analysis - CodeQL.

## Code Analysis - CodeQL

GitHub's [CodeQL](https://codeql.github.com/) performs semantic code analysis on every push and pull request,
complementing Snyk's SAST coverage with GitHub-native findings.

* Analyzes Go and JavaScript/TypeScript codebases
* Detects security vulnerabilities, bugs, and code quality issues using GitHub's query suites
* Results appear directly in the GitHub Security tab alongside Snyk findings

CodeQL analysis results in GitHub Security tab

## Principle of Least Privilege

All GitHub Actions workflows follow the principle of least privilege. Permissions are set at the
job level, not the workflow level, and are scoped to the minimum required.

| Permission | Granted To | Reason |
| - | - | - |
| contents: read | All jobs (default) | Read repository code |
| contents: write | Tag creation, releases | Create git tags and releases |
| security-events: write | Snyk jobs | Upload SARIF to Security tab |
| id-token: write | Cloud auth, npm publish | OIDC federation, npm provenance |
| pull-requests: write | PR test reporters | Post test results as PR comments |

## Tailscale VPN

Enterprise deployment workflows authenticate through [Tailscale](https://tailscale.com/) before
accessing any infrastructure. This ensures that CI/CD runners can only reach deployment targets
through an encrypted, identity-aware network - never over the public internet.

```yaml theme={null}
- name: Authenticate Tailscale
  uses: tailscale/github-action@v4
  with:
    oauth-client-id: '${{ secrets.TS_OAUTH_CLIENT_ID }}'
    oauth-secret: '${{ secrets.TS_OAUTH_SECRET }}'
    tags: 'tag:gha-ci'
    version: 1.84.0
```

* OAuth-based authentication - No long-lived API keys; runners authenticate via OAuth client credentials
* Version pinned - Tailscale 1.84.0 to prevent unexpected behavior from updates
* Tagged runners - gha-ci tag enables Tailscale ACL policies scoped to CI/CD access

## StepSecurity

[StepSecurity](https://www.stepsecurity.io/) automatically hardens GitHub Actions workflows by applying
security best practices across all CI/CD pipelines.

* Adds permissions blocks to workflows that are missing them
* Pins action versions to full SHAs where mutable tags were used
* Detects insecure patterns like unquoted interpolations and artifact poisoning risks

StepSecurity automated security hardening applied to GitHub Actions workflows

## CODEOWNERS

Critical paths in the repository are protected by a CODEOWNERS file, ensuring that changes to
security-sensitive areas require review from designated maintainers before merging.

CODEOWNERS file enforcing review gates on security-critical paths
