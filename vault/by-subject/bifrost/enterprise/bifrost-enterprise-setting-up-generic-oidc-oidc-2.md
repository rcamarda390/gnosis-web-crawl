---
title: "SSO using OIDC: Step 5: Configure Bifrost"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use SSO using OIDC: Step 5: Configure Bifrost."
relates_to: ["bifrost-enterprise-setting-up-generic-oidc-oidc", "bifrost-enterprise-setting-up-generic-oidc-oidc-3"]
---

# SSO using OIDC

> Source: https://docs.getbifrost.ai/enterprise/setting-up-generic-oidc/oidc.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use SSO using OIDC: Step 5: Configure Bifrost.

## Step 5: Configure Bifrost

<Steps>
  <Step title="Open User Provisioning and choose Generic OIDC">
    In your Bifrost dashboard, go to **Governance** → **User Provisioning**.

    Select **Generic OIDC Provider** and click **Next**.

    <Frame caption="Select Generic OIDC Provider from the list of identity providers.">
      <img src="https://mintcdn.com/bifrost/SXZ0FKfb8GppuoXc/media/user-provisioning/generic-oidc/bifrost-provider-selection.png?fit=max&auto=format&n=SXZ0FKfb8GppuoXc&q=85&s=a8cb4a31700b06f69d5688ba053c14ee" alt="Bifrost Choose Provider screen with Generic OIDC Provider selected" width="2912" height="1664" data-path="media/user-provisioning/generic-oidc/bifrost-provider-selection.png" />
    </Frame>
  </Step>

  <Step title="If your IdP is on a private network, add a trusted network">
    Skip this step if your IdP is reachable on the public internet.

    A self-hosted IdP on `10.x`, `172.16-31.x`, or `192.168.x` is blocked by that guard until you explicitly trust its range, and discovery fails with an error like:

    ```
    Invalid issuer URL: access to IP 10.20.4.11 is not allowed
    Invalid issuer URL: host idp.internal.company.com resolves to a disallowed address 10.20.4.11
    ```

    On the **Provider Configuration** screen, click **Trusted Networks** → **Add network**, then enter:

    | Field | Value |
    | - | - |
    | **IP or CIDR** | The range your IdP resolves to - e.g. `10.20.0.0/16`. A bare IP such as `192.168.1.50` is treated as a single host (`/32`, or `/128` for IPv6). |
    | **Description** | Optional label, e.g. `On-prem Keycloak` |

    Add the range **before** clicking **Discover endpoints** - the allowlist is read at discovery time.

## Step 5: Configure Bifrost (cont. 1)

    <Frame caption="The Trusted Networks control on the Provider Configuration screen, shown for self-hostable providers.">
      <img src="https://mintcdn.com/bifrost/cK_CsstX8kfrVcBE/media/user-provisioning/generic-oidc/bifrost-trusted-networks.png?fit=max&auto=format&n=cK_CsstX8kfrVcBE&q=85&s=3bb5d7aad4e57c85ab3a0b6345e08911" alt="Bifrost Generic OIDC Provider Configuration screen with a Trusted Networks button above the Issuer URL field" width="2908" height="1604" data-path="media/user-provisioning/generic-oidc/bifrost-trusted-networks.png" />
    </Frame>

    To remove a range later, reopen the same **Trusted Networks** sheet and delete the row.

    You can also declare the allowlist in `config.json` instead of the dashboard:

    ```json theme={null}
    {
      "scim_config": {
        "enabled": true,
        "provider": "generic",
        "trusted_networks": [{ "cidr": "10.20.0.0/16", "description": "On-prem Keycloak" }],
        "config": { "...": "provider fields" }
      }
    }
    ```

    Or, on Helm:

    ```yaml theme={null}
    bifrost:
      scim:
        enabled: true
        provider: "generic"
        trustedNetworks:
          - cidr: "10.20.0.0/16"
            description: "On-prem Keycloak"
    ```

    Declaring the key makes the file own the whole list: it replaces whatever is stored, and an explicit `[]` clears ranges added from the dashboard. Omit the key entirely to leave dashboard-managed ranges alone.
  </Step>

  <Step title="Fill in the provider configuration">
    Enter the credentials you copied in Step 3:

    | Field | Value |
    | - | - |
    | **Issuer URL** | Your IdP's OIDC issuer URL (no trailing slash) |
    | **Client ID** | Application Client ID |
    | **Client Secret** | Application Client Secret |
    | **Audience** | Optional - the expected `aud` claim. Defaults to Client ID. |
