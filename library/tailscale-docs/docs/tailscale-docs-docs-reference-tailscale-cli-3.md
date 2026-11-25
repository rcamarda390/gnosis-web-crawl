---
title: "Tailscale CLI: bugreport"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/tailscale-cli.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailscale CLI: bugreport."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-tailscale-cli-4.md
---

# Tailscale CLI

> Source: https://tailscale.com/docs/reference/tailscale-cli.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailscale CLI: bugreport.

## bugreport

> Note:
>
> The bugreport command is available in Tailscale v1.8 or later. If this command is not available to you, consider [updating][docs-update] your Tailscale client.

Generate a bug report with diagnostic information.

The bugreport command makes it easier to report bugs to the Tailscale team by marking diagnostic logs with indicators to make triage easier.

If you encounter a connectivity issue, run tailscale bugreport on the device experiencing the issue at the time you encounter it.

```shell
tailscale bugreport
```

This command prints a random identifier into diagnostic logs, which you can share with our team.

Identifiers look like this:

```shell
BUG-1b7641a16971a9cd75822c0ed8043fee70ae88cf05c52981dc220eb96a5c49a8-20210427151443Z-fbcd4fd3a4b7ad94
```

This command shares no personally identifiable information and is unused unless you share the bug identifier with our team.

Available flags:

* --diagnose Prints additional verbose information about the system to the Tailscale logs after generating a bugreport identifier, which can then be viewed by our support team. Defaults to false.
* --record Pause and then write another bugreport. Use this flag to create an initial bugreport identifier. During the pause, perform the action that reproduces your issue. Then, press ENTER to create a second bugreport identifier. Share both bug identifiers with our team. Defaults to false.

## cert

Generate Let's Encrypt certificate and key files on the host for [HTTPS certificates][docs-enabling-https] in your tailnet.

> Note:
>
> If you are trying to serve a folder of files or reverse proxy to an HTTP service, use the [tailscale serve][ar-serve] command instead.

```shell
tailscale cert hostname.tails-scales.ts.net
```

Alternatively, if you want to save the certificate and private key to files, you can use the --cert-file and --key-file arguments:

```shell
tailscale cert --cert-file=cert.pem --key-file=key.pem hostname.tails-scales.ts.net
```

The certificates provided by Let's Encrypt have a 90-day expiry and require periodic renewal. When a certificate is delivered as files on disk which you then move to an install location, such as when using tailscale cert, the [tailscaled daemon][docs-tailscaled] doesn't know where to place a renewed certificate or how to install it. As a result, you are responsible for renewing any certificates that you create using tailscale cert.

If a certificate is handled without the user initiating any file-based certificate installation (such as when using the [Caddy integration of Tailscale][xt-gh-tailscale-caddy-tailscale]) then the certificate will automatically renew without the user doing anything.

Available flags:

* --cert-file=<cert> Specify the certificate output path.
* --key-file=<key> Specify the private key output path.
* --min-validity=<duration> Request a specified minimum remaining validity on the returned certificate. duration can be any value parseable by [time.ParseDuration()][xt-go-time-parseduration]. For example, use 120h to set the duration to five days.
* --serve-demo Serve on port :443 using the cert as a demo, instead of writing out the files to disk.

## cert (cont. 1)

> Note:
>
> The --min-validity flag lets you ensure that the returned certificate is valid for at least the specified duration. If you specify a duration longer than the [certification lifetime set by Let's Encrypt][xt-lets-encrypt-cert-lifetime], it uses the maximum lifetime set by Let's Encrypt.

## dns

The dns command lets you access [Tailscale DNS settings][docs-dns]. It's available in Tailscale v1.74.0 and later.

Subcommands:

* status Print the configuration of the local DNS forwarder and the tailnet-wide [MagicDNS][docs-magicdns] configuration.
* query Perform a DNS query using the local DNS forwarder. It's available in Tailscale v1.76.0 and later.

Available flags for status:

* --all Outputs advanced debugging information.

Available flags for status and query:

* --json Output in JSON format.
