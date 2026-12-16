---
title: "v2.3.2"
category: changelogs
audience: agent
tags: ["bifrost-changelogs"]
source_url: https://docs.getbifrost.ai/changelogs/v2.3.2.md
last_reviewed: 2026-12-16
verified_against: "docs.getbifrost.ai changelogs snapshot 2026-12-16"
task: "Use v2.3.2."
relates_to:
---

# v2.3.2

> Source: https://docs.getbifrost.ai/changelogs/v2.3.2.md · Verified against: docs.getbifrost.ai changelogs snapshot 2026-12-16 · Last reviewed: 2026-12-16 · Task: Use v2.3.2.

> v2.3.2 changelog - 2026-10-20

> [tab] NPX
>
> ```bash theme={null}
> npx -y @maximhq/bifrost --transport-version v2.3.2
> ```

> [tab] Docker
>
> ```bash theme={null}
> docker pull maximhq/bifrost:v2.3.2
> docker run -p 8080:8080 maximhq/bifrost:v2.3.2
> ```

Bifrost(HTTP)

2.3.2

## 🔒 Security

* Go 1.27.3 - Security release for [CVE-2026-111943](https://groups.google.com/g/golang-announce/c/66pojueaQek) in crypto/x509: certificate chains through a small set of intermediates from a specific Certificate Authority are no longer accepted by Verify, which covers every TLS connection Bifrost makes to providers, MCP servers and other upstreams. Bifrost now builds with Go 1.27.3, and the Docker images (Dockerfile, Dockerfile.local, Dockerfile.redhat) move to golang:1.27.3-alpine3.24. Custom Go plugins must be rebuilt with Go 1.27.3 to load.

## 🔧 Maintenance

* Dependency Upgrades - Bumped core to v1.13.1 and framework to v1.10.1 across all modules

## 🗄️ Database Migrations

* No new database migrations in this release.

Core

1.13.1

* chore: upgraded Go to 1.27.3

Framework

1.10.1

* chore: upgraded Go to 1.27.3 and core to v1.13.1

compat

0.5.1

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

governance

1.10.1

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

jsonparser

1.6.12

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

logging

1.10.1

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

maxim

1.7.12

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

mocker

1.6.12

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

modelcatalogresolver

1.1.12

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

otel

1.6.2

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

prompts

1.1.12

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

routing

1.2.2

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

semanticcache

1.7.2

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1

telemetry

1.9.2

* chore: upgraded Go to 1.27.3, core to v1.13.1 and framework to v1.10.1
