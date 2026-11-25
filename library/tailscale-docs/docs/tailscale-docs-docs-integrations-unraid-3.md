---
title: "Access Unraid NAS from anywhere: Automatically join containers to your tailnet"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/integrations/unraid.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Access Unraid NAS from anywhere: Automatically join containers to your tailnet."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-unraid.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-integrations-unraid-2.md
---

# Access Unraid NAS from anywhere

> Source: https://tailscale.com/docs/integrations/unraid.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Access Unraid NAS from anywhere: Automatically join containers to your tailnet.

## Automatically join containers to your tailnet

You can automate the adding of containers to your tailnet programmatically using a Tailscale OAuth client secret.

1. Tailscale prerequisites:
   1. Create an appropriate [tag][docs-tags] in your [tailnet policy file][docs-tailnet-policy-file].
   2. Generate an [OAuth client][docs-oauth-client] with permissions to Read and Write [Auth Keys][docs-auth-keys].
   3. Enable [HTTPS certificates][docs-https-certs] for your tailnet.
2. In the Unraid web interface, select a container for creation.
   1. In the Add Container menu, set Use Tailscale to on.

   2. Enter an appropriate hostname for the container in your tailnet.

   3. Select Tailscale Show Advanced Settings.

   4. Enter the following string in the Tailscale Extra Parameters field, making sure to update the values with your own:

      ```shell
      --authkey=tskey-client-kQ3XbSTPg921CNTRL-teMgW7PkZ2No9xr1CRTt1N7k45u3MnKpZ --advertise-tags=tag:example
      ```

   5. Select Apply.

   6. Your service should now be available with a TLS certificate from the following location:

      ```shell
      https://myservice.example.ts.net
      ```

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-auto-approvers]: /docs/reference/syntax/policy-file#auto-approvers

[docs-device-approval]: /docs/features/access-control/device-management/device-approval

[docs-exit-nodes]: /docs/features/exit-nodes

[docs-https-certs]: /docs/how-to/set-up-https-certificates

[docs-install]: /docs/how-to/quickstart

[docs-key-expiry]: /docs/features/access-control/key-expiry

[docs-oauth-client]: /docs/features/oauth-clients

[docs-quick-exit-nodes]: /docs/features/exit-nodes/use

[docs-subnets]: /docs/features/subnet-routers

[docs-tags]: /docs/features/tags

[docs-tailnet-policy-file]: /docs/features/tailnet-policy-file

[xt-libvirt]: https://libvirt.org/

[xt-qemu]: https://www.qemu.org/

[xt-unraid-tailscale-docker]: https://docs.unraid.net/go/tailscale-docker/

## Automatically join containers to your tailnet (cont. 1)

[xt-unraid-tailscale]: https://docs.unraid.net/go/tailscale/

[xt-unraid]: https://unraid.net/
