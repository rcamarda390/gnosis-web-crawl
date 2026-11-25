---
title: "Aperture configuration reference: flags"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/aperture/configuration.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Aperture configuration reference: flags."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-39.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-aperture-configuration-41.md
---

# Aperture configuration reference

> Source: https://tailscale.com/docs/aperture/configuration.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Aperture configuration reference: flags.

## flags

The flags section enables experimental features that are not yet generally available. Each flag is identified by a string key and contains a value boolean. All flags default to disabled (false). Adding a flag to the configuration enables it.

```json
{
  "flags": {
    "direct_access_api": {
      "value": true
    }
  }
}
```

Each key is a flag ID. The value object must contain a value field set to true to enable the flag. Setting value to false or omitting the flag entirely leaves the feature disabled. The preceding example enables the direct provider access API. Refer to [direct provider access][docs-aperture-direct-access] for what that flag turns on.

#### Flag reference

The flags in this reference carry one of two statuses:

* Private. Tailscale manages these outside your Aperture configuration. You cannot enable them, and Aperture rejects them in your configuration.
* Deprecated. These no longer do anything. The feature they gated is always on.

Tailscale manages the following flags outside your Aperture configuration. Do not add them to your configuration: Aperture reports each as unknown flag "{key}" in flags config, which blocks the save.

| Flag ID                            | Name                             | Status  |
| ---------------------------------- | -------------------------------- | ------- |
| mcp_apps                         | MCP Apps                         | Private |
| disable_liveness_check           | Disable Liveness Check           | Private |
| disable_hook_request_compression | Disable Hook Request Compression | Private |
| portal_root                      | Portal Root                      | Private |
| connector_identity_headers       | Connector Identity Headers       | Private |

These flags are deprecated. The features they gated are always available, so you can remove them from your configuration.

## flags (cont. 1)

| Flag ID             | Name              | Status     |
| ------------------- | ----------------- | ---------- |
| chat_ui           | Chat UI           | Deprecated |
| connectors        | Connectors        | Deprecated |
| web_tools         | Web Tools         | Deprecated |
| connector_labels  | Connector Labels  | Deprecated |
| capture_retention | Capture Retention | Deprecated |

Web search and fetch no longer require the web_tools flag. Availability depends on your gateway's configuration.

The configuration API rejects a deprecated flag when you add it to a saved configuration. Aperture preserves an existing deprecated flag for compatibility. The flags have no effect and you can remove them.

> Note:
>
> The Administration > Feature Flags page at /admin/settings/feature-flags never lists Private or Deprecated flags.

#### Validation behavior

Unknown flag IDs produce a validation warning: unknown flag "{key}" in flags config. This warning blocks saves through the API or admin dashboard, where warnings are treated as errors.

#### Connectors flags

The connectors flag is deprecated. Connectors, including the [connectors][ar-connectors-section] configuration section, the Connectors page at /admin/settings/connectors, and the /v1/connectors/ REST API endpoints, are always available and no longer require a flag. If your configuration still sets connectors, you can remove it.

The connector_labels flag is also deprecated. Connector labels, including the labels field on a connector, label:<name> grant matching, and the label fields at /admin/settings/connectors, are always available. Removing the gate cannot narrow anyone's access, because label grants only ever add access. If your configuration still sets connector_labels, you can remove it.

For the full connectors configuration schema, refer to the [connectors][ar-connectors-section] section on this page and the [connectors feature guide][docs-aperture-connectors].
