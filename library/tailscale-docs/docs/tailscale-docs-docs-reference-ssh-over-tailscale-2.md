---
title: "Protect your SSH servers using Tailscale: How can I run SSH servers securely?"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/reference/ssh-over-tailscale.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Protect your SSH servers using Tailscale: How can I run SSH servers securely?."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ssh-over-tailscale.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-ssh-over-tailscale-3.md
---

# Protect your SSH servers using Tailscale

> Source: https://tailscale.com/docs/reference/ssh-over-tailscale.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Protect your SSH servers using Tailscale: How can I run SSH servers securely?.

## How can I run SSH servers securely?

Although you can permit SSH connections from the public internet, any public SSH server will be subject to automated and
possibly targeted attacks. The automated login attempts often begin within minutes: there are many compromised servers
that are constantly scanning the public internet for SSH servers with oversimplified usernames and passwords. The
greatest risk comes from weak passwords, which is why the modern best practice is to disable passwords entirely.

There is also a smaller risk of compromise through bugs in the SSH server software. Known bugs in older versions of SSH
server software may allow unauthorized access, and there is always the risk of new bugs being discovered in up-to-date
software. An administrator must ensure that the server is kept up-to-date.

While authentication keys are a stronger alternative to passwords, SSH doesn't force users to ever rotate
keys. [In practice, almost no one does][bl-rotate-ssh-keys]. Worse, SSH authentication private keys are often stored as normal
files, which means someone can copy them. This puts many SSH servers at risk, as the possibility of an authentication key being
stolen increases over time as the server accumulates infrequently or never rotated authentication keys.

Authentication keys stored on a hardware token (such as those sold by Yubikey, Touch ID, smart cards, and other FIDO2
tokens) cannot be copied, which significantly reduces the risk of the authentication key being stolen: the token must be
physically taken (making purely remote attacks difficult or impossible). Hardware tokens are an excellent choice when
available, but it can be expensive to supply them to all employees and provisioning them is extra administrative
overhead: each token generates its own authentication key and the tokens themselves can be misplaced, lost or stolen.
The price of these tokens has dropped over time but their use is still unfortunately not ubiquitous.

## How can I run SSH servers securely? (cont. 1)

Some SSH servers can authenticate sessions using certificates from a trusted private certificate authority. Certificates
combine normal authentication keys with a signature from the certificate authority and an expiration time. The main
difference from normal authentication keys is that the server only needs to store the certificate authority's public key
and trusts that users' authentication keys are acceptable if the certificate authority has issued a certificate. This
solves the biggest usability issue of key rotation: updating the servers is no longer required. Additional security
comes from automatically enforced key rotation because the certificates expire. A certificate authority can also sign
SSH host keys, which addresses the problem of verifying the host key when a user connects, as long as the SSH client
trusts the certificate authority.

Setting up the certificate authority infrastructure required to grant, revoke and manage certificates is quite complex
and the certificate authority's private key must be very well protected. Today, certificates for SSH are not commonly
used outside of large enterprises.

An SSH bastion (sometimes called an SSH jump host or SSH jump box) is used by some organizations or users as a gateway to
a protected internal network. Users must connect to this bastion first before they can access the protected servers. The
bastion typically has extra monitoring in place to detect intrusions. Unfortunately, bastions are often inconvenient,
high-latency and cannot get at the root of the key rotation problem without additional administrative controls.

## Advantages of using SSH with Tailscale

Tailscale works well with SSH clients and SSH servers, improving security and offering a better user experience.
