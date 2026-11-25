---
title: "Security at Bifrost: Dockerfile Hardening (cont. 1)"
category: general
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/security.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Security at Bifrost: Dockerfile Hardening (cont. 1)."
relates_to:
  - by-subject/bifrost/general/bifrost-security.md
  - by-subject/bifrost/general/bifrost-security-3.md
---

# Security at Bifrost

> Source: https://docs.getbifrost.ai/security.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security at Bifrost: Dockerfile Hardening (cont. 1).

## Dockerfile Hardening (cont. 1)

```dockerfile theme={null}
# Runtime stage excerpt (production)
FROM <fips-validated-alpine-base>
WORKDIR /app

COPY --from=builder /app/main .
COPY --from=builder /app/docker-entrypoint.sh .

# Give the data dir group-0 ownership and group-write so the fail-fast
# entrypoint can write config.db/logs.db under an arbitrary (OpenShift-assigned)
# UID without needing CAP_CHOWN at runtime.
RUN mkdir -p "$APP_DIR/logs" && \
    adduser -D -s /bin/sh appuser && \
    chown -R appuser:appuser /app && \
    chown -R appuser:0 "$APP_DIR" && \
    { [ "$APP_DIR" = "/app" ] || chmod -R g=rwX "$APP_DIR"; } && \
    chmod +x /app/docker-entrypoint.sh
# Numeric UID:GID (group 0) so kubelet can verify runAsNonRoot and the container
# stays writable under arbitrary OpenShift UIDs.
USER 1000:0

ENTRYPOINT ["/app/docker-entrypoint.sh"]
CMD ["/app/main"]
```

FIPS-compliant hardened base image in Dockerfile

## Docker Scout

[Docker Scout](https://docs.docker.com/scout/) is enabled at the Docker Hub repository level for the
maximhq/bifrost image. Every image pushed to Docker Hub is automatically scanned for CVEs against
continuously updated vulnerability databases.

Docker Scout image score showing vulnerability assessment

## GCP Artifact Registry Scanning

Enterprise images are pushed to GCP Artifact Registry (and AWS ECR for select environments).
GCP Artifact Registry provides [built-in vulnerability scanning](https://cloud.google.com/artifact-registry/docs/analysis)
that automatically analyzes container images for OS and language package vulnerabilities.

## Supply Chain Security

### GitHub Actions SHA Pinning

All GitHub Actions in the open-source repository are pinned to exact commit SHAs - not mutable version
tags. This prevents supply chain attacks where a compromised action maintainer could push malicious code
to an existing tag.

```yaml theme={null}
# Every action is pinned to a full SHA with a version comment
- uses: actions/checkout@de0fac2e4500dabe0009e67214ff5f5447ce83dd # v6.0.2
- uses: actions/setup-go@4b73464bb391d4059bd26b0524d20df3927bd417 # v6.3.0
- uses: docker/build-push-action@10e90e3645eae34f1e60eeb005ba3a3d33f178e8 # v6.19.2
```

Coverage:

| Repository | Pinning Strategy | Actions Pinned |
| - | - | - |
| bifrost (OSS) | Full SHA with version comment | 103 / 103 (100 %) |
| bifrost-enterprise | Full SHA with version comment | 103 / 103 (100 %) |

### NPM Provenance

Published npm packages include [SLSA provenance attestations](https://docs.npmjs.com/generating-provenance-statements),
providing a verifiable link between the published package and its source commit.

```yaml theme={null}
permissions:
  id-token: write  # Required for npm provenance

# ...
npm publish --provenance --access public
```

### Dependency Pinning in CI

All language runtimes are pinned to specific versions across CI workflows to ensure reproducible builds
and prevent unexpected behavior from runtime updates.

| Runtime | Pinned Version | Used For |
| - | - | - |
| Go | 1.27.4 | Core build, tests |
| Node | 25 | UI build, npm packages |
| Python | 3.11 / 3.12 | 3.12 for integration and live tests (matches tests/integrations/python/.python-version), 3.11 for PR tests, OpenAPI bundling and Snyk |
| uv | SHA-pinned via astral-sh/setup-uv | Python package management |

Python test dependencies are locked via uv.lock files for deterministic, reproducible installs:

```
tests/integrations/python/uv.lock
tests/live/python/uv.lock
```

Pinned dependency versions across CI workflows

## Dependency Management - Dependabot

Dependabot monitors four ecosystems on a weekly schedule, automatically opening pull requests for
outdated or vulnerable dependencies.

> [card] Go Modules
>
> Covers /core, /framework, /transports, /plugins/*, and /examples/**

> [card] npm Packages
>
> Covers /ui, /npx, and /examples/**

> [card] Docker Images
>
> Monitors base images in /transports

> [card] GitHub Actions
>
> Tracks action version updates across all workflows

A separate Dependabot Alerts workflow runs daily and automatically
creates GitHub issues for any open Dependabot security alerts, categorized by severity and ecosystem.
