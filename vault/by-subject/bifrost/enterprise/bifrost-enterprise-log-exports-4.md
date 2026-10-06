---
title: "Log Exports: Verifying the setup"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Log Exports: Verifying the setup."
relates_to: ["bifrost-enterprise-log-exports", "bifrost-enterprise-log-exports-3"]
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Log Exports: Verifying the setup.

## Verifying the setup

1. Send a request through Bifrost.
2. Confirm a row appears in the logs DB (visible via the UI's **Logs** screen).
3. List the bucket under your `prefix/`. You should see one or more objects per request.
4. Open the log entry in the UI. The payload pane should render the content fetched from object storage.

If the bucket stays empty, check the Bifrost logs for `objectstore` errors. The most common causes are missing credentials, a region/endpoint mismatch, or a bucket policy that blocks the credentials' principal.

This documentation is built and hosted on [Mintlify](https://mintlify.com), a developer documentation platform.
