---
title: "Host a private web server with Docker"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/solutions/host-private-server-docker.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Host a private web server with Docker."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-solutions-host-private-server-docker-2.md
---

# Host a private web server with Docker

> Source: https://tailscale.com/docs/solutions/host-private-server-docker.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Host a private web server with Docker.

Last validated Oct 27, 2026

## Introduction

Self-hosting a web application often requires configuring network access, TLS certificates, a reverse proxy, and authentication. [Tailscale Serve][docs-tailscale-serve] can handle network access and HTTPS while keeping the application available within your Tailscale network (known as a tailnet). Serve uses a valid certificate for the host's [MagicDNS][docs-magicdns] name, and your [access control rules][docs-access-control] decide who can connect. You don't need to expose the Docker-published port to your LAN or the public internet.

In this guide, you'll set up Docker on a Linux host, run a containerized web application with its published port bound to the host's loopback interface, and use Serve to provide access over HTTPS. When you finish, your application will be reachable from your tailnet with a valid certificate, and you'll have the option to restrict access to a specific group of users.

While this guide was tested on Linux 24.04, both Docker and Tailscale Serve work on other operating systems as well as other Linux versions.

## Prerequisites

Before you begin this guide, you'll need the following:

* A Tailscale account. [Create a free Personal account](https://login.tailscale.com/start) if you don't have one already.
* A Linux device to host the web server.
* The Tailscale client installed on that device and joined to your tailnet. For more information, refer to [Install Tailscale on Linux][docs-install-linux].
* The ability to run Docker on the device. This guide assumes Ubuntu 24.04. Other distributions should work as long as you can install Docker 28.0.0 or later on them. Check your Docker version by running docker version.
* [MagicDNS][docs-magicdns] and [HTTPS certificates][docs-enabling-https] enabled for your tailnet, so Serve can issue a certificate for your device.
* A second device in your tailnet with a web browser, to confirm the server is reachable from the tailnet.
* Permission to update your [tailnet policy file][docs-tailnet-policy-file] if you plan to restrict access as described in optional Step 5.

## Step 1: Install Docker

On the device that will host the web server, if you haven't already done so, [install Docker Engine][xt-docker-install].

Depending on your Docker configuration, you might need to prefix the Docker commands in this guide with sudo. To run Docker commands without sudo, refer to the Docker topic [Manage Docker as a non-root user][xt-docker-non-root].

> Warning:
>
> Adding a user to the docker group grants root-level privileges on systems using the standard Docker daemon. For an alternative that reduces these privileges, refer to the Docker topic [Docker rootless mode][xt-docker-rootless].

Confirm the installation:

```shell
docker run --rm hello-world
```

Docker pulls the hello-world image and prints a confirmation message. If the start of the message displays text similar to the following, Docker is working.

```shell
Hello from Docker!
This message shows that your installation appears to be working correctly.
```

Now that Docker is installed, you can run an application.
