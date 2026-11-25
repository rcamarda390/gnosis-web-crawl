---
title: "Code on iPad using Visual Studio Code, Caddy, and code-server: Step 3: Use HTTPS with Caddy"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/code-on-ipad-vscode-caddy-code-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Code on iPad using Visual Studio Code, Caddy, and code-server: Step 3: Use HTTPS with Caddy."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-code-on-ipad-vscode-caddy-code-server.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-code-on-ipad-vscode-caddy-code-server-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-code-on-ipad-vscode-caddy-code-server-4.md
---

# Code on iPad using Visual Studio Code, Caddy, and code-server

> Source: https://tailscale.com/docs/solutions/code-on-ipad-vscode-caddy-code-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Code on iPad using Visual Studio Code, Caddy, and code-server: Step 3: Use HTTPS with Caddy.

## Step 3: Use HTTPS with Caddy

code-server's basic features work well over plain HTTP. Your connection is secure as long as you're connecting over an encrypted and authenticated
Tailscale link. However, some features, like using the system clipboard, will be unavailable because web browsers require HTTPS for them to work. To make code-server fully functional, you'll need to set up an HTTPS connection with certificates.

Caddy automatically recognizes and uses certificates for your Tailscale network (*.ts.net), and can use Tailscale's HTTPS certificates.

First, [ensure you've enabled HTTPS certificates for your tailnet][docs-enabling-https].

Then, on your server, request a Let's Encrypt certificate. To do this, you need your machine name and your [tailnet name][docs-tailnet-name]. You can find your tailnet DNS name in the [DNS](https://console.tailscale.com/admin/dns) page of the admin console. You can also run the tailscale cert command without arguments, and it will tell you the domain to use:

```shell
tailscale cert
```

The usage message gives you the details you need:

```
Usage: tailscale cert [flags] <domain>
For domain, use "machine-name.tailnet-name.ts.net".
```

Run tailscale cert with sudo and provide the domain:

```shell
sudo tailscale cert machine-name.tailnet-name.ts.net
```

The command displays the following output, indicating it created the certificate files:

```
Wrote public cert to machine-name.tailnet-name.ts.net.crt
Wrote private key to machine-name.tailnet-name.ts.net.key
```

Then, install Caddy on the server running code-server. On Ubuntu, install Caddy with the following commands:

## Step 3: Use HTTPS with Caddy (cont. 1)

```shell
sudo apt install -y debian-keyring debian-archive-keyring apt-transport-https curl
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/gpg.key' | sudo gpg --dearmor -o /usr/share/keyrings/caddy-stable-archive-keyring.gpg
curl -1sLf 'https://dl.cloudsmith.io/public/caddy/stable/debian.deb.txt' | sudo tee /etc/apt/sources.list.d/caddy-stable.list
chmod o+r /usr/share/keyrings/caddy-stable-archive-keyring.gpg
chmod o+r /etc/apt/sources.list.d/caddy-stable.list
sudo apt update
sudo apt install caddy
```

This installs Caddy's dependencies, adds Caddy's official package repository to your package manager sources, and installs Caddy as a service.

Now configure Caddy to use your Tailscale domain name. Edit /etc/caddy/Caddyfile with a text editor:

```shell
sudo nano /etc/caddy/Caddyfile
```

Replace the contents of the file with the following, using your domain name and your Tailscale IP address:

```
machine-name.tailnet-name.ts.net {
  reverse_proxy 100.x.y.z:8080
}
```

This defines a reverse proxy which forwards requests on to your code-server instance.

Save the file and exit the editor.

Installing Caddy on Ubuntu using the official scripts runs the Caddy server under the caddy user. For Tailscale to work with Caddy, you have to tell tailscaled to allow the caddy user to get the certificate.

Open the file /etc/default/tailscaled with your text editor:

```shell
sudo nano /etc/default/tailscaled
```

Add the following line to the file to allow the caddy user access to fetch certificates:

```
TS_PERMIT_CERT_UID=caddy
```

Review the [tailscaled][docs-tailscaled] documentation for more information on its configuration options.

Save the file. Now restart the tailscaled service to apply the changes:

```shell
sudo systemctl reload tailscaled
```

Reload Caddy to apply the configuration changes you made:

```shell
sudo systemctl reload caddy
```

## Step 3: Use HTTPS with Caddy (cont. 2)

Visit https://machine-name.domain-alias.ts.net on your iPad to connect to code-server. This time, all features that require a valid HTTP certificate work as expected.
