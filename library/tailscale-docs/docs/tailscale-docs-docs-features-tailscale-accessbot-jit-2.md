---
title: "Use device posture for just-in-time access: Set custom posture attributes by using the API"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-accessbot-jit.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use device posture for just-in-time access: Set custom posture attributes by using the API."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-accessbot-jit.md
---

# Use device posture for just-in-time access

> Source: https://tailscale.com/docs/features/tailscale-accessbot-jit.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use device posture for just-in-time access: Set custom posture attributes by using the API.

## Set custom posture attributes by using the API

```
POST /api/v2/device/{deviceID}/attributes/{attributeKey}
```

Create or update a custom posture attribute on the specified device. User-managed attributes must be in the custom namespace, which is indicated by prefixing the attribute key with custom:.

#### Parameters

##### deviceID (required in URL path)

The ID of the device on which to set the custom posture attribute.

##### attributeKey (required in URL path)

The name of the posture attribute to set. This must be prefixed with custom:.

Keys have a maximum length of 128 characters including the namespace, and can only contain letters, numbers, underscores, and colon.

Keys are case-sensitive. Keys must be unique, but are checked for uniqueness in a case-insensitive manner. For example, custom:MyAttribute and custom:myattribute cannot both be set within a single tailnet.

All values for a given key need to be of the same type, which is determined when the first value is written for a given key. For example, custom:myattribute cannot have a numeric value (87) for one node and a string value ("78") for another node within the same tailnet.

##### Posture attribute value (required in POST body)

```json
{
  "value": "foo"
}
```

A value can be either a string, number, or boolean.

A string value can have a maximum length of 255 characters, and can only contain letters, numbers, underscores, and periods.

A number value is an integer and must be a JSON safe number (up to 2^53 - 1).

##### Posture attribute expiry (optional in POST body)

```json
{
  "value": "foo",
  "expiry": "2024-04-23T18:25:43.511Z"
}
```

An expiry can be any time in the future, formatted as an [RFC3339][xt-rfc-3339] string. When set, the device attribute will automatically be removed at the time specified.

##### Posture attribute comment (optional in POST body)

```json
{
  "value": "foo",
  "expiry": "2024-04-23T18:25:43.511Z",
  "comment": "access needed to inspect logs on prod vm"
}
```

## Set custom posture attributes by using the API (cont. 1)

A comment can be added to give a reason why an attribute was added.

#### Request example

```shell
curl "https://api.tailscale.com/api/v2/device/11055/attributes/custom:my_attribute" \
-u "tskey-api-xxxxx:" \
--data-binary '{"value": "my_value", "expiry": "2024-04-23T18:25:43.511Z"}'
```

#### Response

The response is 2xx on success. The response body is currently an empty JSON object.

[ar-expiry-property]: #posture-attribute-expiry-optional-in-post-body

[co-api-device-posture-attr]: /api#tag/devices/GET/device/{deviceId}/attributes

[docs-device-posture]: /docs/features/device-posture

[docs-just-in-time-access]: /docs/features/access-control/just-in-time-access

[xt-accessbot]: https://github.com/tailscale/accessbot

[xt-rfc-3339]: https://www.rfc-editor.org/rfc/rfc3339.html

[xt-slack-automation]: https://api.slack.com/automation
