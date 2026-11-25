---
title: "Log Exports: Configuration via Helm"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/log-exports.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Log Exports: Configuration via Helm."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-log-exports-6.md
---

# Log Exports

> Source: https://docs.getbifrost.ai/enterprise/log-exports.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Log Exports: Configuration via Helm.

## Configuration via Helm

Use the chart's storage.logsStore.objectStorage values. For Azure identity mode:

```yaml theme={null}
storage:
  logsStore:
    objectStorage:
      enabled: true
      type: azure
      bucket: bifrost-logs
      endpoint: https://myaccount.blob.core.windows.net
      prefix: bifrost
      compress: true
```

For connection-string authentication, replace endpoint with existingSecret naming a Kubernetes Secret. Its default key is connection-string; override it with connectionStringKey. See [Helm storage](by-subject/bifrost/deployment-guides/bifrost-deployment-guides-helm-storage.md) for an example.

### BYO config.json

If you prefer to manage the full config.json yourself, mount it as a Secret and point the chart at it. Use the same logs_store.object_storage blocks shown in the config.json section verbatim.

## Configuration via the UI

The web UI does not currently expose a form for logs_store.object_storage. To enable payload offload:

1. Edit config.json (or the Helm values) using the snippets above.
2. Restart Bifrost so the new log store wiring takes effect.
3. Confirm new requests are landing in the bucket by browsing the configured prefix/ path.

Once configured, the existing Logs screen in the UI transparently fetches payloads from object storage when you open a log entry. No UI changes are needed on the read path.

## Verifying the setup

1. Send a request through Bifrost.
2. Confirm a row appears in the logs DB (visible via the UI's Logs screen).
3. List the bucket under your prefix/. You should see one or more objects per request, ending in .json.gz or, with format: parquet, .parquet.
4. Open the log entry in the UI. The payload pane should render the content fetched from object storage.

If the bucket stays empty, check the Bifrost logs for objectstore errors. The most common causes are missing credentials, a region/endpoint mismatch, or a bucket policy that blocks the credentials' principal.
