---
title: "Content Logging: Choosing a configuration"
category: features
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/features/observability/content-logging.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Content Logging: Choosing a configuration."
relates_to: ["bifrost-features-observability-content-logging", "bifrost-features-observability-content-logging-2"]
---

# Content Logging

> Source: https://docs.getbifrost.ai/features/observability/content-logging.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Content Logging: Choosing a configuration.

## Choosing a configuration

**Metadata only, everywhere.** Set `disable_content_logging: true` on the client and on every connector. Confirm no connector is capturing headers you did not intend to export.

**Metadata in Bifrost, content retained for security review.** Set `disable_content_logging: true` and `retain_content_in_object_storage: true`, with object storage configured. Restrict bucket access to the reviewing team.

**Content on by default, suppressed for sensitive traffic.** Leave `disable_content_logging: false`, enable `allow_per_request_content_storage_override`, and send `x-bf-disable-content-logging: true` on the requests that need it.

**Content in Bifrost, not in third-party tools.** Leave the client setting off and set `disable_content_logging: true` on each connector.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
