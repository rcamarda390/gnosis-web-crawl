---
title: "Use device posture for just-in-time access"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-accessbot-jit.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Use device posture for just-in-time access."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-accessbot-jit-2.md
---

# Use device posture for just-in-time access

> Source: https://tailscale.com/docs/features/tailscale-accessbot-jit.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Use device posture for just-in-time access.

Last validated Jan 19, 2026

> Note: Just-in-time access is available for [the Premium and Enterprise plans](https://tailscale.com/pricing).

As noted in [Just-in-time access][docs-just-in-time-access], Tailscale provides several ways for you to provide just-in-time (JIT) access to resources in your Tailscale network (known as a tailnet).

This topic describes usage of custom device posture attributes with expiry for JIT, and provides an example Slack workflow where users can request temporary access by using Slack.

Device attributes have an [optional expiry property][ar-expiry-property] that lets you set a time in the future to expire the attribute. When set, the device attribute automatically expires at the specified time. You can use this to provide just-in-time access to resources by assigning attributes like custom:prodAccess to a device for a given time.

## Tailscale Slack Accessbot

[Tailscale Access][xt-accessbot] is an open-source example [Slack Workflow App][xt-slack-automation] developed by Tailscale that lets users use Slack to request instantaneous, time-bound access, to Tailscale resources from other people in their organization.

Inside Slack, a user can use the Request Tailscale Access shortcut to Tailscale Access. This will prompt them for:

* what they want to access
* which device they want to access it from
* how long they need access for
* who should approve their access
* why they need the access

Tailscale Access request access form in Slack

If there are Tailscale devices owned by a user with an email address matching the Slack user who requested access, a list of those devices will be displayed. The user will also get prompted with a list of all devices in a tailnet.

When the request has been submitted, the selected approver will be notified and they can choose to approve or deny the request. Upon approval, the workflow will add the required attribute to the selected device with an expiry set to the selected time.

For detailed instructions to configure, deploy, or develop with Accessbot, refer to the [tailscale/accessbot repository][xt-accessbot] on GitHub.

## Posture attributes API with Expiry

If Tailscale Slack Accessbot does not suit your needs, you can use custom device posture attributes with expiry to build a similar tool for your organization. This section is an extended version of the [Posture attributes API][co-api-device-posture-attr] from the [device posture][docs-device-posture] topic that contains additional information about attribute expiry.

## Get posture attributes by using the API

```
GET /api/v2/device/{deviceID}/attributes
```

Retrieve all posture attributes for the specified device. This returns a JSON object of all the key-value pairs of posture attributes for the device.

#### Parameters

##### deviceID (required in URL path)

The ID of the device to fetch posture attributes for.

#### Request example

```shell
curl "https://api.tailscale.com/api/v2/device/11055/attributes" \
-u "tskey-api-xxxxx:"
```

#### Response

The response is 200 on success. The response body is a JSON object containing all the posture attributes assigned to the node. Attribute values can be strings, numbers, or booleans.

```json
{
  "attributes": {
    "custom:myScore": 87,
    "custom:diskEncryption": true,
    "custom:myAttribute": "my_value",
    "node:os": "linux",
    "node:osVersion": "5.19.0-42-generic",
    "node:tsReleaseTrack": "stable",
    "node:tsVersion": "1.40.0",
    "node:tsAutoUpdate": false
  },
  "expiries": {
    "custom:myScore": "2024-04-23T18:25:43.511Z",
  }
}
```

* attributes: a key-value map of all attributes associated with a given node. The values can be either a number, string, or boolean.

* expiries: a key-value map of attributes that has an expiry time, and when they will expire. Any attribute without an expiry is omitted. If there are no attributes with expiries, the entire expiries field is omitted.
