---
title: "Host a private web server with Docker: Step 2: Run a container bound to the host's loopback interface"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/host-private-server-docker.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Host a private web server with Docker: Step 2: Run a container bound to the host's loopback interface."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker-3.md
---

# Host a private web server with Docker

> Source: https://tailscale.com/docs/solutions/host-private-server-docker.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Host a private web server with Docker: Step 2: Run a container bound to the host's loopback interface.

## Step 2: Run a container bound to the host's loopback interface

Run the application you want to share. This guide uses the nginx image as a stand-in for your own application. Substitute whichever image you're hosting.

The important detail is the port mapping. Publish the container's port to the host's loopback interface (127.0.0.1) rather than to all interfaces:

```shell
docker run -d \
  --name private-web \
  --restart unless-stopped \
  -p 127.0.0.1:8080:80 \
  nginx
```

The -p 127.0.0.1:8080:80 flag maps port 80 inside the container to port 8080 on the host's loopback interface. Other devices can't connect directly to the published port, but Serve can reach the application locally and provide access over your tailnet.

> Note:
>
> If you publish the port as -p 8080:80 instead of the full -p 127.0.0.1:8080:80, Docker binds it to all host interfaces by default. Docker's firewall rules can also bypass rules configured with some operating system firewalls such as ufw on Ubuntu. Depending on your setup, this could allow traffic to port 8080 from the host's local network or the public internet. Keep the 127.0.0.1: prefix to limit access to the published port to the host.

Confirm the container is running:

```shell
docker ps
```

A message similar to the following confirms that the container is running:

```shell
CONTAINER ID   IMAGE     COMMAND                  CREATED              STATUS              PORTS                    NAMES
79e3fd4a378f   nginx     "/docker-entrypoint.…"   About a minute ago   Up About a minute   127.0.0.1:8080->80/tcp   private-web
```

Confirm the container is responding on the host:

```shell
curl http://127.0.0.1:8080
```

If the curl command returns the nginx welcome page, or your own application, the container is ready to share.

## Step 2: Run a container bound to the host's loopback interface (cont. 1)

> Tip:
>
> If you prefer to manage the container using a configuration file, you can use Docker Compose. Create a compose.yaml file with the same local-only port binding:
>
> ```yaml
> services:
>   web:
>     image: nginx
>     container_name: private-web
>     restart: unless-stopped
>     ports:
>       - "127.0.0.1:8080:80"
> ```
>
> Then start it with docker compose up -d. Use this as an alternative to the docker run command above.

Now that your application is running, share it to your tailnet.

## Step 3: Share the container with Tailscale Serve

Put Tailscale Serve in front of the container. Serve handles HTTPS using a certificate for your device's MagicDNS name and proxies requests to the local port.

Run the following command on the Linux device:

```shell
tailscale serve --bg 8080
```

The --bg flag keeps Serve running after you close your terminal and resumes sharing automatically after the host reboots or Tailscale restarts.

Serve confirms the configuration and prints the URL for your server:

```shell
Available within your tailnet:

https://<machine-name>.<tailnet-name>.ts.net/
|-- proxy http://127.0.0.1:8080

Serve started and running in the background.
To disable the proxy, run: tailscale serve --https=443 off
```

If your tailnet isn't yet configured for Serve, the command prints a login server URL instead. Open it in a browser and follow the prompts to enable HTTPS certificates and Serve for your tailnet, then run the command again.

Check what the device is currently serving at any time:

```shell
tailscale serve status
```

### (Optional) Serve a path instead of the root

If you want the application to appear under a path other than the root of the domain, pass the path with --set-path:

```shell
tailscale serve --bg --set-path=/app 8080
```

The application is then available at https://<machine-name>.<tailnet-name>.ts.net/app. This lets you share several containers from one device, each on its own path, by running the command once per container with a different local port and path.

Now that you're running a web server in your tailnet, access it from a different device.
