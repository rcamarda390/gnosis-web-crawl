---
title: "Sandbox Copilot agent sessions: Trust the sandbox CA certificate on Windows and macOS"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Sandbox Copilot agent sessions: Trust the sandbox CA certificate on Windows and macOS."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-agent-sandboxing-9.md
---

# Sandbox Copilot agent sessions

> Source: https://code.visualstudio.com/docs/agents/run/agent-sandboxing.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Sandbox Copilot agent sessions: Trust the sandbox CA certificate on Windows and macOS.

## Trust the sandbox CA certificate on Windows and macOS

If chat reports Sandbox trusted CA is not installed, a tool that relies on the operating system's certificate store might fail when using sandbox credentials. Installing the sandbox's certificate authority (CA) certificate lets those tools trust the credential proxy's HTTPS connections.

Installation is optional. Tools that support the runtime's per-process certificate bundle can work without it. Missing OS trust doesn't prevent chat from starting, and opening a chat never changes certificate trust. On Linux, the runtime supplies a per-process bundle rather than installing a system trust root.

> [!CAUTION]
> Only install the CA on an agent host you trust. It changes which certificates applications trust, including applications outside the sandbox that use the same store. On Windows, trust applies to all users on the machine and requires administrator approval. On macOS, it applies to your login Keychain and can require your login password.

> [!WARNING]
> Don't disable TLS certificate verification to work around certificate errors.

Choose the procedure for the machine where the agent runs. Installing the CA on your computer doesn't establish trust on a remote machine.

{% tabs id="sandbox-certificate-location" %}
{% tab label="Session on your machine" %}

#### Manage certificate trust in VS Code

For sessions running on your Windows or macOS computer, use VS Code to install the sandbox CA certificate in the operating system's trust store.

1. Select Install in the Sandbox trusted CA is not installed notice, or run Sandbox: Manage Trusted CA from the Command Palette (kb(workbench.action.showCommands)) in a local desktop window.

1. Confirm the target computer and operation, then complete any OS authorization.

1. Restart affected sandboxed tools if needed after the certificate changes.

The command manages trust on that computer, even if the selected chat runs remotely or no chat is open. It doesn't install the certificate on a remote host.

## Trust the sandbox CA certificate on Windows and macOS (cont. 1)

Use the same command to rotate the certificate or remove OS trust. Removing trust can cause tools that rely on the OS store to stop working. It retains the stored certificate and private key, and tools using the per-process bundle can continue to work.

On Windows, installation uses the machine's trusted root certificate store. Installing only in the current user's store isn't sufficient for sandboxed tools.

{% /tab %}
{% tab label="Remote session" %}

#### Remote environments

For a Windows or macOS remote agent host, run the following commands on that host. Desktop VS Code and a separate Copilot CLI installation aren't required there. Use code-insiders instead of code for VS Code Insiders.

1. Open a terminal on the remote machine using the same OS account as the agent host. If the host sets COPILOT_HOME, use the same value.

    Run the commands yourself, not through an agent-executed terminal tool in chat.

1. Create the CA and add it to OS trust:

    ```sh
    code agent sandbox ca create
    code agent sandbox ca trust
    ```

1. Accept the confirmation and any OS authorization. Windows requires administrator approval. macOS might request Keychain authorization.

    If the remote terminal can't complete authorization, use an interactive login on the host. Don't run the agent host as Administrator or SYSTEM to work around authorization errors.

1. Check that the status is installed:

    ```sh
    code agent sandbox ca status
    ```

1. Return to the client and select Refresh in the certificate notice. This checks trust status without changing settings or restarting the host.

If no Refresh action is available, restart the remote agent host and reconnect. Reloading only the client doesn't reliably clear the host's cached status.

To remove OS trust, use the same account and COPILOT_HOME on that host:

```sh
code agent sandbox ca remove
code agent sandbox ca status
```
