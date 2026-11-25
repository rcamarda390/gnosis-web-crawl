---
title: "Sandbox Copilot agent sessions: Trust the sandbox CA certificate on Windows and macOS (cont. 2)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Sandbox Copilot agent sessions: Trust the sandbox CA certificate on Windows and macOS (cont. 2)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-8.md
---

# Sandbox Copilot agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sandbox Copilot agent sessions: Trust the sandbox CA certificate on Windows and macOS (cont. 2).

## Trust the sandbox CA certificate on Windows and macOS (cont. 2)

Accept the confirmation and any OS authorization. The status becomes notInstalled. The stored CA certificate and private key remain.

{% /tab %}
{% /tabs %}

If installation is unavailable, fails, or is managed by your organization, contact your administrator or support.

<details>
<summary>How certificate trust and rotation work</summary>

When credentials are masked, sandboxed tools receive placeholders. For approved destinations, a local proxy substitutes real credentials. It establishes separate encrypted connections with the tool and the destination, presenting its own TLS certificate to the tool and independently verifying the destination's certificate.

Copilot generates a local, self-signed CA, not one issued by a public certificate authority. Installation adds only the public CA certificate to OS trust, not an authentication token. The CA is constrained to configured credential destinations and their DNS subdomains and to TLS server authentication, not code signing or client authentication.

The private key stays in local storage, not in sandboxed tools. It is unencrypted and protected by file system permissions, so other programs running as the same user can access it. Protect that storage and follow your organization's certificate policies. Don't manually copy certificate files or private keys.

Rotating the CA replaces it, which can be necessary when credential destinations change. If the CA was trusted, rotation also updates OS trust and can require authorization.

Domain filtering alone doesn't require CA installation: the proxy can tunnel HTTPS without decrypting it. Installing the certificate doesn't itself redirect or intercept other applications' traffic.

</details>

## Local harness sessions and custom terminal tools

The guidance above targets the default Copilot shell. The following implementations have different configuration and platform support.

### Local harness (deprecated)

The Local harness feature(local-harness) sandboxes terminal commands on macOS and Linux only. Commands inside its sandbox are approved automatically unless they require confirmation to run outside it or with unrestricted network access. Turning off setting(chat.tools.terminal.enableAutoApprove) doesn't prevent approval through sandboxing or session permissions.

These legacy settings don't configure the default Copilot sandbox:

* setting(chat.agent.sandbox.fileSystem.mac) and setting(chat.agent.sandbox.fileSystem.linux) are deprecated platform-specific path settings.
* setting(chat.agent.sandbox.retryWithAllowNetworkRequests) is a deprecated Local terminal setting for requesting a network-enabled retry.
* The former setting(chat.agent.sandbox.allowNetwork) setting migrates to setting(chat.agent.sandbox.network.allowNetwork).

See [Move to Copilot](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-move-to-copilot.md) when migrating an existing workflow.

### Agent Host custom terminal tool (Experimental)

The optional Agent Host custom terminal tool is separate from both the deprecated Local harness and the default Copilot shell. It uses a different terminal sandbox implementation. It isn't supported on Windows, where sessions use the default shell and sandbox runtime.

Don't assume that sandbox capabilities are identical across implementations. Use the default Copilot shell for the setup described in this guide.

## Related resources

* [Manage approvals and permissions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-approvals.md)
* [Understand trust and safety for AI agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-concepts-trust-and-safety.md)
* [Review AI sandbox and network settings](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-ai-settings.md)
