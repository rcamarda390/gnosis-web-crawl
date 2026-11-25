---
title: "Site-to-site networking: Example scenario (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/site-to-site.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Site-to-site networking: Example scenario (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-site-to-site-5.md
---

# Site-to-site networking

> Source: https://tailscale.com/docs/features/site-to-site.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Site-to-site networking: Example scenario (cont. 1).

## Example scenario (cont. 1)

      ```shell
      ip route add 100.64.0.0/10 via 172.16.100.2
      ip route add 192.0.2.0/24 via 172.16.100.2
      ```

4. Update the tailnet [access control policies][docs-access-control] to allow communication between the subnets. In the following example, the tailnet policy file permits all traffic between the subnets using [grants][docs-grants]:

   ```json
   {
     "grants": [
       {
         "src": ["100.64.0.0/10"], // CIDR range of subnet A
         "dst": ["192.0.2.0/24"], // CIDR range of subnet B
         "ip": ["*"]
       },
       {
         "src": ["192.0.2.0/24"], // CIDR range of subnet B
         "dst": ["100.64.0.0/10"], // CIDR range of subnet A
         "ip": ["*"]
       }
     ]
   }
   ```

5. Test the [connectivity][docs-troubleshoot-connectivity] between subnet A and subnet B:

   Now a device in subnet A can connect to a device in subnet B (and vice versa) without either needing to install the Tailscale client. You can test the connection by running the ping command from a subnet A device to a subnet B device. For example, ping 172.16.100.3 from 198.0.2.3:

   ```shell
   ping 172.16.100.3

   PING 172.16.100.3 (172.16.100.3) 56(84) bytes of data.
   64 bytes from 172.16.100.3: icmp_seq=1 ttl=64 time=9.34 ms
   64 bytes from 172.16.100.3: icmp_seq=2 ttl=64 time=3.85 ms
   ```

[ar-approve-the-subnet-router]: #approve-the-subnet-router

[ar-clamp-the-mss-to-the-mtu]: #clamp-the-mss-to-the-mtu

[ar-configure-subnet-devices]: #configure-the-other-subnet-devices

[ar-ip-address-forwarding]: #ip-address-forwarding

[ar-subnet-router-configuration-options]: #subnet-router-configuration-options

[docs-4via6-subnets]: /docs/features/subnet-routers/4via6-subnets

[docs-access-control]: /docs/features/access-control

[docs-cli-set]: /docs/reference/tailscale-cli#set

[docs-cli-up]: /docs/reference/tailscale-cli#up

[docs-grants]: /docs/features/access-control/grants

[docs-high-availability]: /docs/how-to/set-up-high-availability

## Example scenario (cont. 2)

[docs-install-aws]: /docs/install/cloud/aws

[docs-installation]: /docs/install

[docs-key-expiry]: /docs/features/access-control/key-expiry

[docs-osi]: /docs/concepts/tailscale-osi

[docs-policy-syntax-autoapprovers]: /docs/reference/syntax/policy-file#autoapprovers

[docs-subnets]: /docs/features/subnet-routers

[docs-tags]: /docs/features/tags

[docs-tags-key-expiry]: /docs/features/tags#key-expiry

[docs-troubleshoot-connectivity]: /docs/reference/troubleshooting/connectivity

[docs-visual-editor]: /docs/features/visual-editor

[xt-ip-route-command]: https://www.man7.org/linux/man-pages/man8/ip-route.8.html

[xt-netplan]: https://netplan.readthedocs.io/en/stable/

[xt-wiki-cidr]: https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing

[xt-wiki-iptables]: https://en.wikipedia.org/wiki/iptables

[xt-wiki-mss]: https://en.wikipedia.org/wiki/Maximum_segment_size

[xt-wiki-mtu]: https://en.wikipedia.org/wiki/Maximum_transmission_unit

[xt-wiki-multiprotocol-label-switching]: https://en.wikipedia.org/wiki/Multiprotocol_Label_Switching

[xt-wiki-vpn]: https://en.wikipedia.org/wiki/Virtual_private_network
