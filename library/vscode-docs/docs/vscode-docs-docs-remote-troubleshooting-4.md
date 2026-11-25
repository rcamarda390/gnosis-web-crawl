---
title: "Remote Development Tips and Tricks: Improving security on multi-user servers"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development Tips and Tricks: Improving security on multi-user servers."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting-5.md
---

# Remote Development Tips and Tricks

> Source: https://code.visualstudio.com/docs/remote/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development Tips and Tricks: Improving security on multi-user servers.

## Improving security on multi-user servers

The Remote - SSH extension installs and maintains the "VS Code Server". The server is started with a randomly generated key, and any new connection to the server needs to provide the key. The key is stored on the remote's disk, readable only by the current user. There is one HTTP path that is available without authentication at /version.

By default, the server listens to localhost on a random TCP port that is then forwarded to your local machine. If you are connecting to a Linux or macOS host, you can switch to using Unix sockets that are locked down to a particular user. This socket is then forwarded instead of the port.

> Note: This setting disables connection multiplexing so configuring public key authentication is recommended.

To configure it:

1. Ensure you have a local OpenSSH 6.7+ SSH client on Windows, macOS, or Linux and an OpenSSH 6.7+ Linux or macOS Host (Windows does not support this mode).

2. Switch Remote - SSH into socket mode by enabling Remote.SSH: Remote Server Listen On Socket in your local VS Code [User settings](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md).

Listen on socket VS Code setting

3. If you've already connected to the SSH Host, select Remote-SSH: Kill VS Code Server on Host... from the Command Palette (kbstyle(F1)) so the setting takes effect.

If you encounter an error when connecting, you may need to enable socket forwarding on your SSH Host's [sshd config](https://www.ssh.com/ssh/sshd_config/). To do so:

1. Open /etc/ssh/sshd_config in a text editor (like vi, nano, or pico) on the SSH host (not locally).
2. Add the setting  AllowStreamLocalForwarding yes.
3. Restart the SSH server. (On Ubuntu, run sudo systemctl restart sshd.).
4. Retry.

## Troubleshooting hanging or failing connections

If you are running into problems with VS Code hanging while trying to connect (and potentially timing out), there are a few things you can do to try to resolve the issue.

General troubleshooting: Remove the server

One command helpful to troubleshoot a variety of Remote-SSH issues is Remote-SSH: Kill VS Code Server on Host. This will remove the server, which can fix a wide range of issues and error messages you may see, such as "Could not establish connection to server_name: The VS Code Server failed to start."

See if VS Code is waiting on a prompt

Enable the remote.SSH.showLoginTerminal [setting](by-subject/vscode-docs/docs/vscode-docs-docs-configure-settings.md) in VS Code and retry. If you are prompted to input a password or token, see Enabling alternate SSH authentication methods for details on reducing the frequency of prompts.

If you are still having trouble, set the following properties in settings.json and retry:

```json
"remote.SSH.showLoginTerminal": true,
"remote.SSH.useLocalServer": false
```

Work around a bug with some versions of Windows OpenSSH server

Due to a bug in certain versions of OpenSSH server for Windows, the default check to determine if the host is running Windows may not work properly. This does not occur with OpenSSH server that ships with Windows 1909 and below.

Fortunately, you can work around this problem by specifically telling VS Code if your SSH host is running Windows by adding the following to settings.json:

```json
"remote.SSH.useLocalServer": false
```

You can also force VS Code to identify a particular host as Windows using the following property:

```json
"remote.SSH.remotePlatform": {
    "host-in-ssh-config-or-fqdn": "windows"
}
```

A fix has been merged so this problem should be resolved in a version of the server greater than 8.1.0.0.

Enable TCP Forwarding on the remote host
