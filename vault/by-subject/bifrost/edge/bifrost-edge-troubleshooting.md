---
title: "Troubleshoot Edge setup"
category: edge
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/edge/troubleshooting.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Troubleshoot Edge setup."
relates_to: ["bifrost-edge-troubleshooting-2"]
---

# Troubleshoot Edge setup

> Source: https://docs.getbifrost.ai/edge/troubleshooting.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Troubleshoot Edge setup.

> Resolve configuration, sign-in, certificate, traffic-capture, and gateway failures during Edge onboarding.

Open **Diagnostics** from the Edge tray first. It reports the current service, account, configuration, certificate, traffic-capture, gateway, and MCP state, and provides a remedy for each failure. You can also download a support log archive from the Diagnostics window.

## Configuration

<AccordionGroup>
  <Accordion title="The tray says configuration is required">
    Edge does not have a Bifrost URL yet.

    For a direct installation, select **Sign in**, enter the externally reachable HTTPS URL of the Bifrost deployment, wait for the agent to apply it, and select **Sign in** again.

    For a managed installation, confirm `config.json` exists at the platform path and contains a non-empty `base_url`:

    ```json theme={null}
    {
      "base_url": "https://<your-bifrost-host>"
    }
    ```
  </Accordion>

  <Accordion title="Configuration changes are not reaching the device">
    Edge applies central settings on the next poll. Check the configured poll interval and the **Configuration is up to date** check in Diagnostics.

    If the last successful fetch is stale, confirm the device can reach the Bifrost URL. The agent continues using the last configuration it received while the connection is unavailable.
  </Accordion>
</AccordionGroup>

## Sign-in and identity

<AccordionGroup>
  <Accordion title="Sign-in says user provisioning is not configured">
    IdP sign-in is unavailable until a provider is enabled under **Governance → User Provisioning**. Configure and verify the provider, or use the virtual-key path if **Allow virtual key sign-in** is enabled.
  </Accordion>

  <Accordion title="The virtual key is not accepted">
    Confirm the key is active and was entered without surrounding whitespace. Also confirm **Allow virtual key sign-in** is enabled in Edge Settings. The agent does not store a key that Bifrost rejects.
  </Accordion>

  <Accordion title="The device limit is reached">
    The Bifrost license has no available Edge device seat. Remove an obsolete device registration if appropriate, or contact your Bifrost representative about the licensed limit, then retry sign-in.
  </Accordion>

  <Accordion title="The user signs in but has no usable policy or key">
    Confirm that the Bifrost user resolves to an active virtual key. Check the user's role and access-profile assignment first. Edge can also resolve active keys assigned directly to the user, through a team, or through a team in the user's business unit.
  </Accordion>
</AccordionGroup>
