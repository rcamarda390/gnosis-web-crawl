---
title: "Protect your SSH servers using Tailscale: Tailscale replaces the SSH bastion, reducing latency and avoiding bottlenecks"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/ssh-over-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Protect your SSH servers using Tailscale: Tailscale replaces the SSH bastion, reducing latency and avoiding bottlenecks."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ssh-over-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ssh-over-tailscale-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ssh-over-tailscale-4.md
---

# Protect your SSH servers using Tailscale

> Source: https://tailscale.com/docs/reference/ssh-over-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Protect your SSH servers using Tailscale: Tailscale replaces the SSH bastion, reducing latency and avoiding bottlenecks.

## Tailscale replaces the SSH bastion, reducing latency and avoiding bottlenecks

If you have a global footprint, your traffic might have to traverse a long distance to pass through the bastion before
reaching the SSH server, adding significant latency and sometimes limiting throughput as well. Alternatively, you can
operate multiple bastions, which adds complexity.

Tailscale removes the need for a bastion entirely by keeping SSH servers on a private mesh network that has
peer-to-peer connections and end-to-end encryption. Not only is SSH more secure this way, it's also typically faster
than using a bastion.

## Automatic key rotation for the private network

While Tailscale does not manage your SSH authentication keys, it does manage access to the private network that permits
access to the SSH servers. The Tailscale client [rotates its keys][bl-tailscale-key-management] according to a
configurable time interval.

If a client device is lost or stolen, the device can be immediately deleted from the admin console. If not deleted from
the admin console, then when the device's key expires, it can no longer access the Tailscale network. In either case, the
device loses access until an authorized user successfully logs back into the Tailscale client. Multifactor
authentication is required during login if enabled in your SSO configuration, providing additional security.

## Verify connections and users

Normally upon first connection to an SSH server you are shown the SSH host key and you are expected to verify that the
key is correct (most SSH clients save the host key after the first connection). If the key is not correct, that is an
indication that your connection was intercepted by some other server.

Tailscale's server distributes public Tailscale key information to all the Tailscale clients and ensures that if you
successfully connect to a Tailscale IP address, you are connected to the correct device, not an imposter. Therefore
although it is still best practice to verify the SSH host key, you can be assured that the connection is not being
intercepted.

Tailscale also helps the SSH server verify the identity of the user connecting to it. When a Tailscale IP address
appears in the server's logs, an administrator can later look up which user that IP address belongs to. For maximum
security, the SSH server can be configured to restrict which IP addresses a username can connect from. Since the
Tailscale IP address of a user's device remains fixed unless it is deleted from the Tailscale network, this can be used
as additional proof of the user's identity.

## Only authorized users can connect to the SSH server

Normally when using SSH, anyone on a public or private network can try to connect to the SSH server. Using SSH with
Tailscale, only people who are part of your network and authorized by your network's access control policies can connect to the SSH server.
By [removing SSH access from the public internet][docs-secure-server-ubuntu], the risk posed by automated scanning attacks (or
random users trying to connect to your SSH server) is eliminated because there is nothing for them to connect to.

[Tailscale access control policies][docs-access-control] ensure that only authorized users have access to connect to the SSH server. By explicitly stating
which users are allowed to access the SSH server, it is significantly more difficult to be compromised by a stolen
authentication key or weak password (however this is not a substitute for managing authentication keys and passwords).

## Smoothly switch between networks

The Tailscale client is able to detect network changes and can switch which network connection it uses to reach other
Tailscale clients without affecting the applications using the Tailscale network. In other words, if you switch between
Ethernet and Wi-Fi, between Wi-Fi networks, or between Wi-Fi and a cellular network, then if your SSH client is
connected through Tailscale, it may pause briefly but will stay connected (assuming that the network switch occurs
reasonably quickly).
