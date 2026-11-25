---
title: "Tailnet Lock: Enable Tailnet Lock (cont. 1)"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/tailnet-lock.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Tailnet Lock: Enable Tailnet Lock (cont. 1)."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-2.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-tailnet-lock-4.md
---

# Tailnet Lock

> Source: https://tailscale.com/docs/features/tailnet-lock.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Tailnet Lock: Enable Tailnet Lock (cont. 1).

## Enable Tailnet Lock (cont. 1)

When you run the tailscale lock init command provided by the admin console, the command creates and displays ten disablement secrets. You need only a single disablement secret to disable Tailnet Lock, not all ten, although tailscale lock init generates ten. Make note of the disablement secrets displayed in the output. The disablement secrets are long passwords needed to disable your Tailnet Lock. For more information about disablement secrets, refer to [tailscale lock disable][docs-tailscale-lock-lock-disable].

> Warning:
>
> The disablement secrets display only when you initialize Tailnet Lock. If you lose your disablement secrets, and you did not provide one to Tailscale support, the tailnet cannot be recovered. Ensure that you securely store the disablement secrets. Some options include using your organization's secure storage like a password manager, or printing them and storing them in a secure safe.

After tailscale lock init completes successfully:

* All existing nodes in the tailnet are signed by the trusted Tailnet Lock keys.
* The set of trusted Tailnet Lock keys is distributed to the existing nodes.
* Nodes verify the signature of a peer's node key before allowing a connection.
* All new node keys must be [signed][ar-add-node] by an existing Tailnet Lock key.

> Note:
>
> When Tailnet Lock is enabled, each node relies on the initial state of Tailnet Lock sent to it from the control plane ([Trust on First Use][docs-tailnet-lock-whitepaper-tofu]). To confirm that the initial state has not been compromised, you can verify the provisioned state of Tailnet Lock on each node by running the [tailscale lock status][docs-tailscale-lock-lock-status] command and checking the list of trusted signing keys. All nodes in your tailnet should report the same set of signing keys, which should match the Tailnet Lock keys of your designated signing nodes.

## Disable Tailnet Lock

You need to be an [Owner, Admin, or IT admin](by-subject/tailscale-docs/docs/tailscale-docs-docs-reference-user-roles.md) of a tailnet to disable Tailnet Lock.

#### Tailscale admin console

1. Open the [Device management](https://console.tailscale.com/admin/settings/device-management) page of the admin console.
2. Select Disable Tailnet Lock.
3. For Disablement secret, enter a [disablement secret][ar-disablement-secrets] that you stored securely when you enabled Tailnet Lock.
4. Select Disable Tailnet Lock.

#### Tailscale CLI

Run the [tailscale lock disable][docs-tailscale-lock-lock-disable] command, specifying a [disablement secret][ar-disablement-secrets] that you stored securely when you enabled Tailnet Lock.

```shell
tailscale lock disable <disablement-secret>
```

Once you use the specified disablement secret, the Tailscale coordination server distributes it to all nodes in the tailnet and you should consider it public.

If you re-enable Tailnet Lock, for example, by running the tailscale lock init command again, you get new disablement secrets.

If you encounter a significant issue with Tailnet Lock for your entire tailnet and can't disable it by using the [Device management](https://console.tailscale.com/admin/settings/device-management) page (for example, if you can't locate your disablement secret), you could run the tailscale lock local-disable command on each of your nodes to make your tailnet in effect ignore Tailnet Lock. For details, refer to [tailscale lock local-disable][docs-tailscale-lock-lock-local-disable].
