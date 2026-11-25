---
title: "Tailnet Lock: Configuration audit logging"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnet-lock.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock: Configuration audit logging."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-6.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-8.md
---

# Tailnet Lock

> Source: https://tailscale.com/docs/features/tailnet-lock.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock: Configuration audit logging.

## Configuration audit logging

Enabling, disabling, or modifying Tailnet Lock configuration creates events that will appear in the [configuration audit logs][docs-audit-logging].

Independent of configuration audit logging, you can run the [tailscale lock log][docs-tailscale-lock-lock-log] command on a node to find recent Tailnet Lock changes to your tailnet.

## Tailnet Lock state

Tailnet Lock tries to store data in the Tailscale state directory of each node:

* If you use the macOS, Windows, iOS, Android, and tvOS clients, the state directory is set automatically.
* If you run the [tailscaled daemon][docs-tailscaled], the state directory is set by the [--statedir][docs-tailscaled-flags] or --state flags.
* If you use the default systemd unit files distributed with the official Tailscale deb, rpm and tar.gz packages, the --state flag is set automatically.
* If you use Tailscale in Docker or Kubernetes, the state directory is set by the [TS_STATE_DIR environment variable][docs-docker-tsstatedir].

If you do not provide a state directory, Tailscale must store Tailnet Lock data in-memory.
This means your node must re-fetch the complete state from the control plane whenever it starts.

We strongly recommend setting a state directory, which removes this control plane startup dependency.

## Limitations

* You need to securely store the [disablement secrets][ar-disablement-secrets] yourself. If you lose your disablement secrets, and you did not provide one to Tailscale support, the tailnet cannot be recovered.
* You can have a maximum of 20 signing nodes in your tailnet.
* To prevent unbounded growth of the TKA, rotate Tailnet Lock keys at most once per year.
* You cannot enable both Tailnet Lock and [device approval][docs-device-approval]—they are mutually exclusive features.
* Tailnet Lock keys are stored on the device. If the device is compromised, the key can be obtained.
* You cannot use an Android device as a signing node, because it cannot be used for signing operations. *This is being worked on.*

[ar-add-a-signing-node]: #add-a-signing-node

[ar-add-node]: #add-a-node-to-a-locked-tailnet

[ar-determine-public-key]: #determine-public-key

[ar-disablement-secrets]: #disablement-secrets

[ar-remove-a-signing-node]: #remove-a-signing-node

[ar-tka]: #tailnet-key-authority

[bl-tailscale-key-management-node-keys]: /blog/tailscale-key-management#node-keys

[docs-acls]: /docs/features/access-control/acls

[docs-audit-logging]: /docs/features/logging/audit-logging

[docs-auth-keys-authkey-pre-signed]: /docs/features/access-control/auth-keys#authkey-pre-signed

[docs-auth-keys-generate-a-key]: /docs/features/access-control/auth-keys#generate-an-auth-key

[docs-auth-keys]: /docs/features/access-control/auth-keys

[docs-cli]: /docs/reference/tailscale-cli

[docs-control-data-planes-control-plane]: /docs/concepts/control-data-planes#control-plane

[docs-control-data-planes-coordination-server]: /docs/concepts/control-data-planes#coordination-server

[docs-device-approval-pre-approve]: /docs/features/access-control/device-management/device-approval#pre-approve-devices-with-an-auth-key

[docs-device-approval]: /docs/features/access-control/device-management/device-approval

[docs-docker-tsstatedir]: /docs/features/containers/docker/docker-params#ts_state_dir
