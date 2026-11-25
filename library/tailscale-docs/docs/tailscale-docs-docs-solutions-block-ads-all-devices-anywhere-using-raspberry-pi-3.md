---
title: "Block ads on all your devices from anywhere using a Raspberry Pi: Step 3: Install Tailscale on your Raspberry Pi"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/block-ads-all-devices-anywhere-using-raspberry-pi.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Block ads on all your devices from anywhere using a Raspberry Pi: Step 3: Install Tailscale on your Raspberry Pi."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-block-ads-all-devices-anywhere-using-raspberry-pi.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-block-ads-all-devices-anywhere-using-raspberry-pi-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-block-ads-all-devices-anywhere-using-raspberry-pi-4.md
---

# Block ads on all your devices from anywhere using a Raspberry Pi

> Source: https://tailscale.com/docs/solutions/block-ads-all-devices-anywhere-using-raspberry-pi.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Block ads on all your devices from anywhere using a Raspberry Pi: Step 3: Install Tailscale on your Raspberry Pi.

## Step 3: Install Tailscale on your Raspberry Pi

To install the Tailscale client, open a terminal session or use the same one from the previous section if it's still open. Then use the following command to download and install the Tailscale package:

```shell
curl -fsSL https://tailscale.com/install.sh | sh
```

Now enable the Tailscale client and instruct the Raspberry Pi not to automatically use the DNS settings for your tailnet, since the Raspberry Pi is the DNS server.

```shell
sudo tailscale up --accept-dns=false
```

When you run the [tailscale up][docs-cli-up] command for the first time, a URL displays in the terminal. Paste the URL into a web browser and log in with the same email address you used to set up your tailnet. You can do this from any device you want, such as a phone or a laptop. Once logged in, go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console and locate the Raspberry Pi in the list to confirm that it's added to your tailnet.

Devices in a tailnet periodically re-authenticate to stay secure through device key expiry, which requires re-authentication after a set period. For devices that should remain continuously connected, such as servers, Raspberry Pis, media centers, smart home hubs, Docker hosts, and NAS devices, you can disable key expiry to avoid any unnecessary disruptions.

To disable key expiry for a device, go to the [Machines](https://console.tailscale.com/admin/machines) page of the admin console, select the  icon next to the device, then select Disable key expiry.

> Warning:
>
> Disabling key expiry reduces security and can expose your network if the device or key is compromised. Only do this for trusted devices and revoke the key immediately if the device is lost or replaced. For more information, refer to [Key expiry][docs-key-expiry].

Next, you'll configure your tailnet DNS settings to point to the Raspberry Pi.

## Step 4: Set Raspberry Pi as the DNS server for your tailnet

To configure the Raspberry Pi as the DNS server for your tailnet, go to the [DNS](https://console.tailscale.com/admin/dns) page of the admin console, and in the Nameservers section, select Add nameserver, then Custom. Then enter the IP address for the Raspberry Pi, select Save, and enable the Override DNS servers toggle.

Configure a custom DNS server in the admin console.

When your devices connect to the tailnet, they use the Raspberry Pi as the DNS server to block most ads. When they're not connected to the tailnet, they use the DNS server set up on the local network, such as your home router.

To verify that your device is using Pi-hole for ad blocking, visit a website that you know contains ads, and they will not display for most sites. You can also try turning the Tailscale client off to make the ads re-appear, then re-enable the Tailscale client.

You can also configure your router's DNS settings to point to the Raspberry Pi to use Pi-hole ad blocking across your entire network.

## Conclusion

In this guide, you set up a Raspberry Pi with Pi-hole and connected it to your tailnet using Tailscale. This configuration gives you an always-on way to block ads and stop trackers, whether you're at home, on public Wi-Fi, or traveling. By routing DNS requests through your Pi-hole, you maintain a cleaner, faster, and more private browsing experience across all your devices, wherever you are.

The Pi-hole application is highly configurable, so be sure to browse the settings and choose what's best suited for your needs. For information, refer to the official [Pi-hole documentation][xt-pi-hole-docs].
