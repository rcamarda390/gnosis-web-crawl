---
title: "Tailscale Serve"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailscale-serve.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale Serve."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailscale-serve-2.md
---

# Tailscale Serve

> Source: https://tailscale.com/docs/features/tailscale-serve.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale Serve.

Last validated Jan 20, 2026

> Note:
>
> The CLI commands for both [Tailscale Funnel][docs-tailscale-funnel] and [Tailscale Serve][docs-tailscale-serve] have changed in the 1.52 version of the Tailscale client. If you've used Funnel or Serve in previous versions, we recommend reviewing the CLI documentation.

Tailscale Serve lets you route traffic from other devices on your Tailscale network (known as a tailnet) to a local service running on your device. You can think of this as sharing the service, such as a website, with the rest of your tailnet. This page provides information about how Serve works and how to get started with it in your tailnet. For more specific use cases, refer to [Tailscale Serve examples][docs-serve-examples].

> Tip:
>
> If you'd like to share local services publicly over the internet, use [Tailscale Funnel][docs-funnel] instead.

> Note:
>
> The following related video provides additional context and examples.

[Serve and Funnel | Tailscale Explained (video)](https://www.youtube.com/watch?v=MpxmfpCl20c)

## Get started with Serve

> Warning:
>
> Tailscale Serve requires you to enable HTTPS certificates in your tailnet.
>
> Additionally, keep in mind that [access control rules][docs-access-control] apply to Serve just like any other service. If you have access control rules that restrict access to certain devices or users, those rules will also apply to the services you're sharing with Serve.

If you don't have HTTPS enabled in your tailnet, the Tailscale CLI command [tailscale serve][docs-cli] provides an interactive web UI that prompts you to allow Tailscale to enable HTTPS on your behalf.

The serve command prompts you as needed and sends you to a web consent page to enable any unmet requirements.

The 'Start using serve' web consent page

Tailscale Funnel is enabled by default. If you don't plan to use [Tailscale Funnel][docs-funnel] on the device, you can turn it off.

## Run Tailscale Serve

If you run the [tailscale serve][docs-cli] command and your tailnet isn't properly configured to use Tailscale Serve, it presents a login server URL that you can follow to enable the feature.

Tailscale Serve lets you serve local directories, files, plain text, or local ports with other devices in your tailnet. For example, you can proxy requests to a web server running at http://127.0.0.1:3000 using the following command:

```shell
tailscale serve 3000
```

Run tailscale serve --help for more examples.

The CLI opens a foreground session that displays the status of what it's serving and the URL you can use to access your server:

```shell
tailscale serve 3000
Available within your tailnet:
https://amelie-workstation.pango-lin.ts.net

|-- / proxy http://127.0.0.1:3000

Press Ctrl+C to exit.
```
