---
title: "Security at Bifrost"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/security.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Security at Bifrost."
relates_to: ["bifrost-security-2"]
---

# Security at Bifrost

> Source: https://docs.getbifrost.ai/security.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Security at Bifrost.

> Overview of security practices across Bifrost's CI/CD pipelines, container images, supply chain, and deployment infrastructure.

Bifrost applies defense-in-depth across its open-source and enterprise repositories. Every pull request,
dependency update, and container image goes through multiple layers of automated security checks before
reaching production.

| Domain | Tool / Practice | Coverage |
| - | - | - |
| Dependency Scanning | Snyk Open Source | Go, Node, Python - all projects |
| SAST | Snyk Code, CodeQL | Full codebase static analysis |
| Container Scanning | Docker Scout | Docker Hub auto-scan on push |
| Artifact Scanning | GCP Artifact Registry | Enterprise container images |
| Dependency Updates | Dependabot | gomod, npm, Docker, GitHub Actions |
| Supply Chain | SHA pinning, npm provenance | 100 % of GitHub Actions (OSS) |
| Container Hardening | FIPS base image, non-root user | Production Dockerfile |
| Security Hardening | StepSecurity, CODEOWNERS | Workflow hardening, code review gates |
| Network Security | Tailscale VPN | Enterprise deployments |

***

## Vulnerability Scanning - Snyk

Bifrost runs two Snyk scanning jobs on every push and pull request. Results are uploaded as
[SARIF](https://docs.github.com/en/code-security/code-scanning/integrating-with-code-scanning/sarif-support-for-code-scanning)
to the GitHub Security tab.

<Tabs>
  <Tab title="Dependency Scanning (Open Source)">
    The **Snyk Open Source** job scans all Go, Node, and Python dependencies for known vulnerabilities.

    ```yaml theme={null}
    snyk test --all-projects --detection-depth=4 --sarif-file-output=snyk.sarif
    ```

    * Scans every module across `core/`, `framework/`, `transports/`, `plugins/`, `ui/`, and `tests/`
    * Detection depth of 4 catches transitive dependencies
    * Snyk CLI pinned to `v1.1303.2`
  </Tab>

  <Tab title="SAST (Snyk Code)">
    The **Snyk Code** job performs Static Application Security Testing on the full codebase.
    A complete build is performed first (Go + Node + Python) so Snyk can analyze compiled artifacts.

    ```yaml theme={null}
    snyk code test --sarif-file-output=snyk-code.sarif
    ```

    * Detects injection flaws, hardcoded secrets, insecure crypto, and other code-level vulnerabilities
    * Builds the full project before scanning for accurate analysis
  </Tab>
</Tabs>

<Note>
  Snyk checks can be skipped by including `--skip-ci` in the first line of a commit message. This is
  intended for documentation-only or CI configuration changes.
</Note>

***

## Dockerfile Hardening

Production containers follow a strict hardening checklist:

<CardGroup cols={2}>
  <Card title="Multi-stage builds" icon="layer-group">
    Three stages - UI builder (Node), Go builder, and minimal Alpine runtime - ensure no build tools or
    source code leak into the final image.
  </Card>

  <Card title="FIPS-compliant base image" icon="lock">
    Production images use a FIPS 140-2 validated Alpine base image with compliant OpenSSL.
  </Card>

  <Card title="Non-root execution" icon="user-shield">
    The FIPS base image includes a dedicated `appuser`. The container runs as this unprivileged user -
    never as root.
  </Card>

  <Card title="Binary stripping" icon="minimize">
    Go binaries are compiled with `-ldflags="-w -s"` to strip debug symbols and DWARF information,
    reducing attack surface and image size.
  </Card>
</CardGroup>

Additional hardening measures:

* **Static builds** - Compiled with `-tags "sqlite_static"` and `-extldflags '-static'` for fully static linking
* **Build verification** - `RUN test -f /app/main || exit 1` ensures the binary exists before proceeding
* **CVE patching** - Enterprise Dockerfiles include targeted patches (e.g., `apk upgrade --no-cache openssl` for CVE-2026-22796)
* **Minimal runtime dependencies** - The FIPS base image provides only essential libraries (`musl`, `libgcc`, `ca-certificates`)
