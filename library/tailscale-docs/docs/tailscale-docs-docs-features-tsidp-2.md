---
title: "tsidp: (Optional) Create an auth key or other credential"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tsidp.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use tsidp: (Optional) Create an auth key or other credential."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tsidp.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tsidp-3.md
---

# tsidp

> Source: https://tailscale.com/docs/features/tsidp.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use tsidp: (Optional) Create an auth key or other credential.

## (Optional) Create an auth key or other credential

If you want to pre-approve adding the tsidp instance to your tailnet, you need an [authentication key][docs-auth-keys] (auth key) or an [OAuth client][docs-oauth-clients]. Without one of these credentials, you need to interactively log in the tsidp instance, before it can join your tailnet.

For purposes of this topic, the credential is an auth key.

1. Open the [Keys](https://console.tailscale.com/admin/settings/keys) page of the admin console.
2. Select Generate auth key.
3. For Description, enter tsidp or another string that you want. This value is used only for organizing your auth keys.
4. (Optional) Configure other settings for the auth key. For information about auth key settings, refer to [Auth keys][docs-auth-keys].
5. Select Generate key.
6. Copy the auth key value and keep it secure. It won't be shown in full again. You need the auth key value later, when you set the TS_AUTHKEY environment variable.
7. Select Done.

## Set up an application capability grant

Access to the tsidp admin user interface and dynamic client registration (DCR) endpoints are denied by default.

To allow access, you need to set up a tailscale.com/cap/tsidp [application capability][docs-grants-app-capabilities] (app capability) grant. For example, to let your tailnet admins access devices with the [tag][docs-tags] tag:server, [create the tag][docs-tags-define-a-tag] and [edit your tailnet policy file][docs-edit-policies] to add a grant like the following:

```json
"grants": [
  {
    // Allow admins to access any device with the tag "tag:server"
    "src": ["autogroup:admin"],
    "dst": ["tag:server"],

    "app": {
      "tailscale.com/cap/tsidp": [
        {
          // allow access to UI
          "allow_admin_ui": true,

          // Security Token Service (STS) controls
          "users":     ["*"],
          "resources": ["*"],

          // extraClaims are included in the id_token
          // recommend: keep this small and simple
          "extraClaims": {
            "bools": true,
            "strings": "Mon Jan 2 15:04:05 MST 2006",
            "numbers": 180,
            "array1": [1,2,3],
            "array2": ["one", "two", "three"]
          },

          // include extraClaims data in /userinfo response
          "includeInUserInfo": true,
        },
      ],
    },
  },
],
```

The following table describes the app fields when you define a tailscale.com/cap/tsidp app capability.

## Set up an application capability grant (cont. 1)

| Field               | Description                                                                         |
| ------------------- | ----------------------------------------------------------------------------------- |
| allow_admin_ui    | Whether the users specified in users can access the tsidp admin user interface. |
| users             | The users that are allowed to request a security token from the STS.                |
| resources         | The resources that a security token provides access to.                             |
| extraClaims       | Any extra claims to include in the security token.                                  |
| includeInUserInfo | Whether to include extra claims in /userinfo responses.                           |

You can add more grants as needed. As an example, you could allow group:sales to access devices that are tagged as tag:sales. That would be a separate grant, containing its own tailscale.com/cap/tsidp definition.

> Warning:
>
> The tsidp app capability schema is in development and might change at any time.

App capability grants are per request and are updated immediately. There is no need to restart tsidp when you create or modify your app capability grant.
