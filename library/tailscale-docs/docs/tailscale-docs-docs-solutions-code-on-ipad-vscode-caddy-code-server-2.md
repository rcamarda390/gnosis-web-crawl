---
title: "Code on iPad using Visual Studio Code, Caddy, and code-server: Step 2: Install and secure code-server"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/code-on-ipad-vscode-caddy-code-server.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Code on iPad using Visual Studio Code, Caddy, and code-server: Step 2: Install and secure code-server."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-code-on-ipad-vscode-caddy-code-server.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-code-on-ipad-vscode-caddy-code-server-3.md
---

# Code on iPad using Visual Studio Code, Caddy, and code-server

> Source: https://tailscale.com/docs/solutions/code-on-ipad-vscode-caddy-code-server.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Code on iPad using Visual Studio Code, Caddy, and code-server: Step 2: Install and secure code-server.

## Step 2: Install and secure code-server

To use code-server with Tailscale, you'll install it on your server and then change its settings so it's only available to devices in your tailnet.

You can install code-server with a script or download pre-built binaries from their [GitHub releases page][xt-gh-code-server-releases]. For this guide, you'll use the script.

On your server, run the following one-line command to install code-server:

```shell
curl -fsSL https://code-server.dev/install.sh | sh
```

The installation program runs, eventually presenting the following output to indicate it's installed:

```
To have systemd start code-server now and restart on boot:
  sudo systemctl enable --now code-server@$USER
Or, if you don't want/need a background service you can run:
  code-server

Deploy code-server for your team with Coder: https://github.com/coder/coder
```

Configure code-server to start on boot by running the following command:

```shell
sudo systemctl enable --now code-server@$USER
```

The command completes with the following message:

```
Created symlink /etc/systemd/system/default.target.wants/code-server@your-user.service → /usr/lib/systemd/system/code-server@.service.
```

code-server is now running on your local machine on port 8080.

By default, code-server only accepts connections from the local device (127.0.0.1) and restricts access with a password. Because you'll only be accessing code-server over Tailscale, and Tailscale already uses your existing single sign-on (SSO) identity provider, there's no need for password-based authentication. You can already trust that you're authorized if you can even access the server. To do this, you'll update code-server's configuration to change how authentication works and the IP address code-server uses.

Open the code-server configuration file at ~/.config/code-server/config.yaml using nano or another text editor:

```shell
nano ~/.config/code-server/config.yaml
```

## Step 2: Install and secure code-server (cont. 1)

The configuration file looks like the following example, with a bind-address set to the local device and password authentication:

```yaml
bind-addr: 127.0.0.1:8080
auth: password
password: <random-password>
cert: false
```

Update the auth field to none, remove the password field, and make the service available only on your Tailscale IP address by changing the bind-addr field to your Tailscale IP address:

```yaml
bind-addr: <100.x.y.z address>:8080
auth: none
cert: false
```

Save the file and exit your editor.

Apply the changes by restarting code-server:

```shell
sudo systemctl restart code-server@$USER
```

The service is now listening, but only on the Tailscale IP address.

On your iPad, ensure you've connected to your tailnet and that your server appears in the Tailscale application's list of devices.

Open a browser and access your server by visiting http://100.x.y.z:8080/, using your IP address.

The code-server UI running in your tailnet.

You've got a working environment, but you can't use all of its features until you enable HTTPS support.
