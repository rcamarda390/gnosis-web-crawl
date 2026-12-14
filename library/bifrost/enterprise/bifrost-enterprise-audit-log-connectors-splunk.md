---
title: "Splunk"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/audit-log-connectors/splunk.md
last_reviewed: 2026-12-14
verified_against: "docs.getbifrost.ai snapshot 2026-12-14"
task: "Use Splunk."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-splunk-2.md
---

# Splunk

> Source: https://docs.getbifrost.ai/enterprise/audit-log-connectors/splunk.md · Verified against: docs.getbifrost.ai snapshot 2026-12-14 · Last reviewed: 2026-12-14 · Task: Use Splunk.

> Stream Bifrost Enterprise audit events to Splunk through an HTTP Event Collector (HEC).

## Overview

The Splunk connector sends each audit event to a Splunk [HTTP Event Collector](https://docs.splunk.com/Documentation/Splunk/latest/Data/UsetheHTTPEventCollector) (HEC) as a JSON event. It works with Splunk Enterprise and Splunk Cloud Platform.

See [Audit log connectors](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md) for setup in the dashboard or config.json, secret handling, retries and delivery status.

## Create a HEC token in Splunk

1. In Splunk, go to Settings > Data inputs > HTTP Event Collector.
2. Open Global Settings and make sure All Tokens is enabled. Note the HTTP port number (8088 by default) and whether SSL is on.
3. Select New Token, give it a name such as bifrost-audit, and continue.
4. Pick the index the events should go to, for example a dedicated bifrost_audit index, and add it to the token's allowed indexes.
5. Leave Enable indexer acknowledgement off unless you plan to turn on indexer acknowledgement in Bifrost.
6. Finish and copy the token value.

On Splunk Cloud Platform the HEC endpoint is https://http-inputs-<stack>.splunkcloud.com:443. On Splunk Enterprise it is your Splunk host on the HEC port, for example https://splunk.example.com:8088.

## Configuration

Splunk connector form

Changing the HEC endpoint asks for the token again before the new destination can be saved or tested.

| Field | Dashboard label | Required | Description |
| - | - | - | - |
| endpoint | HEC endpoint | Yes | Base URL of the HEC, with the port. Bifrost appends /services/collector/event. A full URL that already ends in /services/collector or below is used as given. Must be https unless allow_http is on. |
| token | HEC token | Yes | The HEC token. Secret. |
| index | Index | No | Index to write to. Empty uses the token's default index. The token must be allowed to write to it. |
| source | Source | No | Value of the source field. Default bifrost. |
| sourcetype | Source type | No | Value of the sourcetype field. Default bifrost:audit. |
| host | Host | No | Value of the host field on every event. Empty lets Splunk set it, which is usually the address the HEC request came from. |
| ca_cert | CA certificate | No | PEM CA certificate, for a HEC endpoint signed by a private certificate authority. Secret. |
| insecure_skip_verify | Skip TLS verification | No | Do not verify the HEC server certificate. For testing only. |
| allow_http | Allow plain HTTP | No | Allow an http:// endpoint. The token and every audit event then travel unencrypted. |
| indexer_ack | Indexer acknowledgement | No | Count a batch as sent only once Splunk confirms it was indexed. See Indexer acknowledgement. |
| high_severity_only | High severity only | No | Forward only high severity events. See [Only high severity events](by-subject/bifrost/enterprise/bifrost-enterprise-audit-log-connectors-overview.md). |

## Configuration (cont. 1)

```json theme={null}
{
  "audit_logs": {
    "connectors": [
      {
        "type": "splunk",
        "enabled": true,
        "config": {
          "endpoint": "https://splunk.example.com:8088",
          "token": "env.SPLUNK_HEC_TOKEN",
          "index": "bifrost_audit",
          "host": "bifrost-prod"
        }
      }
    ]
  }
}
```

Changing the endpoint's scheme or host, changing the CA certificate, or turning on Skip TLS verification means you must enter the HEC token again before saving or sending a test event. Bifrost does not send a saved token to a new destination.
