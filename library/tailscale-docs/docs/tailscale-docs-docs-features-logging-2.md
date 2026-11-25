---
title: "Logging overview: Opt out of client logging"
category: docs
audience: agent
tags: ["tailscale-docs"]
source_url: https://tailscale.com/docs/features/logging.md
last_reviewed: 2026-11-25
verified_against: "tailscale-docs snapshot 2026-11-25"
task: "Use Logging overview: Opt out of client logging."
relates_to:
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-logging.md
  - by-subject/tailscale-docs/docs/tailscale-docs-docs-features-logging-3.md
---

# Logging overview

> Source: https://tailscale.com/docs/features/logging.md · Verified against: tailscale-docs snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Logging overview: Opt out of client logging.

## Opt out of client logging

You opt out of client logging on each device individually, using the --no-logs-no-support flag for the [tailscaled][docs-tailscaled] daemon or the equivalent TS_NO_LOGS_NO_SUPPORT environment variable. This disables telemetry and opts the device out of any support that would require that telemetry for debugging.

The flag and the environment variable have the same effect, but flag availability varies by platform. On Windows, only the environment variable is available. On macOS, the flag works only with the command-line [open source tailscaled variant][docs-macos-variants], not the Standalone app or the Mac App Store app. Use the method that matches your platform.

> Note:
>
> If you block client logging, Tailscale may not be able to provide technical support.

#### Windows

This is possible if you set the TS_NO_LOGS_NO_SUPPORT environment variable in %ProgramData%\Tailscale\tailscaled-env.txt:

```powershell
TS_NO_LOGS_NO_SUPPORT=true
```

To track when you can instead use the --no-logs-no-support flag, follow our [GitHub issue][xt-gh-tailscale-issue-5114] for making it easier to use environment variables.

#### macOS

If you are running the open source tailscaled [macOS variant][docs-macos-variants], pass the --no-logs-no-support flag to tailscaled:

```shell
tailscaled --no-logs-no-support
```

To track when you can use the --no-logs-no-support flag for other macOS variants, follow our [GitHub issue][xt-gh-tailscale-issue-5114] for making it easier to use environment variables.

#### Linux

Either use the --no-logs-no-support flag, or set the TS_NO_LOGS_NO_SUPPORT environment variable.

To use the --no-logs-no-support flag, pass it to tailscaled:

```shell
tailscaled --no-logs-no-support
```

To set the TS_NO_LOGS_NO_SUPPORT environment variable, edit /etc/default/tailscaled and add the following line:

```shell
TS_NO_LOGS_NO_SUPPORT=true
```

## Kubernetes Operator logs

The Kubernetes Operator's reconciliation logs are centrally collected for debugging. These logs describe steps the Kubernetes Operator has taken to bring the deployed state in-line with the desired state regarding Kubernetes resources.

Refer to our [privacy policy][co-privacy-policy] to understand the data collected and how we use it.

You can access logs locally using the kubectl logs command.

### Opt out of Kubernetes logging

If you deployed the Kubernetes Operator with Helm, add the TS_NO_LOGS_NO_SUPPORT environment variable to the operatorConfig.extraEnv section:

```yaml
operatorConfig:
  extraEnv:
  - name: TS_NO_LOGS_NO_SUPPORT
    value: "true"
```

If you deployed the Kubernetes Operator with static manifests, add the TS_NO_LOGS_NO_SUPPORT environment variable to the Kubernetes Operator's Deployment:

```yaml
env:
- name: TS_NO_LOGS_NO_SUPPORT
  value: "true"
```

## Network flow logs

> Note: Network flow logs are available for [the Premium and Enterprise plans](https://tailscale.com/pricing).

[Network flow logs][docs-network-flow-logs] are available to help you understand which devices are connecting to one another over time, that is, the *flow* of traffic across your tailnet.

These logs strictly do not contain any information about client operations or contents of network traffic.

Network flow logs must be [enabled][docs-network-flow-logs-enable].

> Note:
>
> Flow logs can be configured to [stream][docs-log-streaming] to a security information and event management (SIEM) system.

## Server logs

[Configuration audit logs][docs-audit-logging] record actions that modify a tailnet's configuration, including the type of action, the actor, the target resource, and the time.

All [users who have access to the admin console][docs-user-roles] can inspect configuration audit logs in the [Logs](https://console.tailscale.com/admin/logs) page of the admin console, and can filter these logs to find specific events.

Configuration audit logs are enabled by default for all tailnets, and are available for the most recent 90 days.

> Note:
>
> Audit logs can be configured to [stream][docs-log-streaming] to a security information and event management (SIEM) system.
