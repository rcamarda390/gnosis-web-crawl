---
title: "Manage telemetry in enterprise environments"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/enterprise/telemetry.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Manage telemetry in enterprise environments."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-telemetry-2.md
---

# Manage telemetry in enterprise environments

> Source: https://code.visualstudio.com/docs/enterprise/telemetry.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Manage telemetry in enterprise environments.

VS Code collects telemetry data to help understand how the product is used and to improve it. Organizations can centrally manage telemetry settings to control what data is collected across their development teams.

This article covers how IT admins configure product telemetry through [enterprise policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) and where to manage agent monitoring separately.

TelemetryLevel is not an organization-wide control for every data transfer. Review independent extension telemetry, agent OpenTelemetry export, and [other online services](by-subject/vscode-docs/docs/vscode-docs-docs-configure-telemetry.md) separately.

## Telemetry-related policies

VS Code provides the following policies for managing telemetry:

| Policy           | Description                                                | VS Code setting                       | Available since |
|------------------|------------------------------------------------------------|---------------------------------------|-----------------|
| TelemetryLevel | Specify the telemetry data level                           | setting(telemetry.telemetryLevel)   | 1.99            |
| EnableFeedback | Configure feedback mechanisms (issue reporter and surveys) | setting(telemetry.feedback.enabled) | 1.99            |

Learn how to [deploy policies](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md) to your organization's devices.

## Configure telemetry level

The TelemetryLevel policy controls VS Code telemetry, first-party extension telemetry, and participating third-party extension telemetry.

> [!NOTE]
> Some third-party extensions might not respect this setting. Consult the specific extension's documentation to learn about its telemetry reporting.

### Telemetry level options

| Value   | Crash reports | Error telemetry | Usage data |
|---------|:-------------:|:---------------:|:----------:|
| all   | ✓             | ✓               | ✓          |
| error | ✓             | ✓               | -          |
| crash | ✓             | -               | -          |
| off   | -             | -               | -          |

Data types:

* Crash reports - Diagnostic information when VS Code crashes
* Error telemetry - Information about errors that don't crash the application
* Usage data - Information about feature usage and performance

### Disable telemetry

To stop product telemetry covered by this policy on managed devices, set TelemetryLevel to off:

Policy value:

```text
off
```

> [!IMPORTANT]
> Setting telemetry to off, crash, or error disables A/B experimentation. This might delay the rollout of new features to your users until they are generally available.

### Enable error telemetry only

To collect only crash reports and error telemetry while disabling usage data, set the TelemetryLevel policy to error:

Policy value:

```text
error
```

## Configure feedback mechanisms

The EnableFeedback policy controls whether users can access feedback mechanisms in VS Code, such as the issue reporter and surveys.

To disable feedback mechanisms, set the EnableFeedback policy to false:

Policy value:

```text
false
```

After deployment, run Developer: Policy Diagnostics on a test device and confirm the effective TelemetryLevel and EnableFeedback values and their sources. See [Verify policy enforcement](by-subject/vscode-docs/docs/vscode-docs-docs-enterprise-policies.md). This confirms policy delivery, not the behavior of extensions that collect telemetry independently.

## Extension telemetry

VS Code extensions might collect their own telemetry data. The setting(telemetry.telemetryLevel) setting affects first-party Microsoft extensions and participating third-party extensions. However, some extensions might not respect this setting and might have their own telemetry configuration.

Review the documentation of extensions used in your organization to understand their telemetry practices.
