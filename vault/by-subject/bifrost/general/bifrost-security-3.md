---
title: "Security at Bifrost: Dependency Pinning in CI"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/security.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Security at Bifrost: Dependency Pinning in CI."
relates_to: ["bifrost-security", "bifrost-security-2", "bifrost-security-4"]
---

# Security at Bifrost

> Source: https://docs.getbifrost.ai/security.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security at Bifrost: Dependency Pinning in CI.

## Dependency Pinning in CI

All language runtimes are pinned to specific versions across CI workflows to ensure reproducible builds
and prevent unexpected behavior from runtime updates.

| Runtime | Pinned Version | Used For |
| - | - | - |
| Go | `1.27.0` | Core build, tests |
| Node | `25` | UI build, npm packages |
| Python | `3.11` | Integration and governance tests |
| uv | SHA-pinned via `astral-sh/setup-uv` | Python package management |

Python test dependencies are locked via `uv.lock` files for deterministic, reproducible installs:

```
tests/integrations/uv.lock
tests/governance/uv.lock
```

<Frame>
  <img src="https://mintcdn.com/bifrost/ReamY_BXNSxMGpnh/media/security/dep-pinning.png?fit=max&auto=format&n=ReamY_BXNSxMGpnh&q=85&s=dbdbc50a9075054ffdfff5a6d19b61d3" alt="Pinned dependency versions across CI workflows" width="5838" height="3364" data-path="media/security/dep-pinning.png" />
</Frame>

***

## Dependency Management - Dependabot

Dependabot monitors four ecosystems on a weekly schedule, automatically opening pull requests for
outdated or vulnerable dependencies.

<CardGroup cols={2}>
  <Card title="Go Modules" icon="golang">
    Covers `/core`, `/framework`, `/transports`, `/plugins/*`, and `/examples/**`
  </Card>

  <Card title="npm Packages" icon="npm">
    Covers `/ui`, `/npx`, and `/examples/**`
  </Card>

  <Card title="Docker Images" icon="docker">
    Monitors base images in `/transports`
  </Card>

  <Card title="GitHub Actions" icon="github">
    Tracks action version updates across all workflows
  </Card>
</CardGroup>

A separate **Dependabot Alerts** workflow runs daily and automatically
creates GitHub issues for any open Dependabot security alerts, categorized by severity and ecosystem.

***

## Code Analysis - CodeQL

GitHub's [CodeQL](https://codeql.github.com/) performs semantic code analysis on every push and pull request,
complementing Snyk's SAST coverage with GitHub-native findings.

* Analyzes Go and JavaScript/TypeScript codebases
* Detects security vulnerabilities, bugs, and code quality issues using GitHub's query suites
* Results appear directly in the GitHub Security tab alongside Snyk findings

<Frame>
  <img src="https://mintcdn.com/bifrost/ReamY_BXNSxMGpnh/media/security/codeql.png?fit=max&auto=format&n=ReamY_BXNSxMGpnh&q=85&s=69badb04b4c2dae681c84e4fc8a41d77" alt="CodeQL analysis results in GitHub Security tab" width="5828" height="3353" data-path="media/security/codeql.png" />
</Frame>

***

## Principle of Least Privilege

All GitHub Actions workflows follow the principle of least privilege. Permissions are set at the
job level, not the workflow level, and are scoped to the minimum required.

| Permission | Granted To | Reason |
| - | - | - |
| `contents: read` | All jobs (default) | Read repository code |
| `contents: write` | Tag creation, releases | Create git tags and releases |
| `security-events: write` | Snyk jobs | Upload SARIF to Security tab |
| `id-token: write` | Cloud auth, npm publish | OIDC federation, npm provenance |
| `pull-requests: write` | PR test reporters | Post test results as PR comments |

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

* **OAuth-based authentication** - No long-lived API keys; runners authenticate via OAuth client credentials
* **Version pinned** - Tailscale `1.84.0` to prevent unexpected behavior from updates
* **Tagged runners** - `gha-ci` tag enables Tailscale ACL policies scoped to CI/CD access
