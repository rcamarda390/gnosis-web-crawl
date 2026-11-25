---
title: "Enabling HTTPS: Provision TLS certificates for your devices"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/how-to/set-up-https-certificates.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Enabling HTTPS: Provision TLS certificates for your devices."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-set-up-https-certificates.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-how-to-set-up-https-certificates-3.md
---

# Enabling HTTPS

> Source: https://tailscale.com/docs/how-to/set-up-https-certificates.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Enabling HTTPS: Provision TLS certificates for your devices.

## Provision TLS certificates for your devices

Using [tailscale cert][docs-cli-cert] (with sudo as needed), Tailscale will automatically request a certificate for this machine on this domain, using [Let's Encrypt][xt-letsencrypt].
Tailscale creates a *.ts.net DNS TXT record for your nodes to complete their [DNS-01 challenges][xt-letsencrypt-dns-challenge].
If you're using Go, the [tailscale.com/client/local.Client.GetCertificate][xt-go-tailscale-get-cert] method implements the
[tls.Config.GetCertificate][xt-go-tls-cert] callback to [do it all automatically][xt-gh-tailscale-servetls].
Your certificate's private key and your Let's Encrypt (ACME) account's private key are generated and stored locally on your machine and Tailscale never sees them.

> Warning:
>
> It is possible to frequently request a new certificate and exceed Let's Encrypt's rate limits. As a result, you may find yourself waiting 34 hours until you can try again. For more information, refer to Let's Encrypt's [rate limits documentation][xt-letsencrypt-rate-limits].

The certificates provided by Let's Encrypt have a 90 day expiry and require periodic renewal. When a certificate is delivered as files on disk which you then move to an install location, such as when using tailscale cert, the [tailscaled daemon][docs-tailscaled] doesn't know where to place a renewed certificate nor how to install it. So for any certificates that you create using tailscale cert, you are responsible for renewing the certificate.

If a certificate is handled without the user initiating any file-based certificate installation, such as when using the [Caddy integration of Tailscale][xt-gh-tailscale-caddy-tailscale], then the certificate will automatically be renewed without the user doing anything.

## Using other TLS certificates

In addition to Let's Encrypt, [Caddy][xt-caddyserve] provides a way to use certificates for your tailnet machines. For details, refer to [Caddy certificates on Tailscale][docs-caddy-certificates].

If you are manually installing a certificate from another certificate provider, consult their documentation for how to configure the machine and how to renew the certificate.

## Disable HTTPS

You can disable HTTPS for your tailnet, but this will break all links and connections that relied on HTTPS.

To disable HTTPS for your tailnet:

1. Open the [DNS](https://console.tailscale.com/admin/dns) page of the admin console.
2. Under HTTPS Certificates, select Disable HTTPS.

If HTTPS is disabled, the certificates for your machines are not revoked. This is so that you can re-enable the feature again for your tailnet if needed. You also cannot invalidate a certificate for a single machine.

If you want to re-enable HTTPS, it will be enabled with the active [tailnet DNS name][docs-tailnet-name-tailnet-dns-name] for your tailnet.
