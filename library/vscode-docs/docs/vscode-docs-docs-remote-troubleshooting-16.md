---
title: "Remote Development Tips and Tricks: Extensions fail to connect to the internet when installed remotely"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote Development Tips and Tricks: Extensions fail to connect to the internet when installed remotely."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting-15.md
---

# Remote Development Tips and Tricks

> Source: https://code.visualstudio.com/docs/remote/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote Development Tips and Tricks: Extensions fail to connect to the internet when installed remotely.

## Extensions fail to connect to the internet when installed remotely

Remote extensions can fail to connect if they use a local proxy configuration that is not valid in the remote environment.

Resolution: Configure the remote environment to use its own proxy settings:

1. While connected to the remote environment, open Settings and select the Remote tab.
2. Disable Http: Use Local Proxy Configuration (http.useLocalProxyConfiguration).
3. Ensure that the remote environment has internet access. If it requires a proxy, configure Http: Proxy (http.proxy) in the Remote settings, or set HTTP_PROXY or HTTPS_PROXY in the environment used to start the remote server.

If you change environment variables, restart the remote server so that it picks up the changes.

## Questions and feedback

### Reporting issues

If you run into an issue with one of the remote development extensions, it's important to collect the correct logs so that we'll be able to help [diagnose your issue](https://aka.ms/vscode-remote/issues/new).

Each remote extension has a command to view its logs.

You can get the Remote - SSH extension logs with Remote-SSH: Show Log from the Command Palette (kbstyle(F1)). When reporting Remote - SSH issues, please also verify if you're able to SSH into your machine from an external terminal (not using Remote - SSH).

Similarly, you can get the Dev Containers extension logs with Dev Containers: Show Container Log.

Like the two above, you can get the WSL extension logs with WSL: Show Log. Also check whether your issue is being tracked upstream in the [WSL repo](https://github.com/microsoft/WSL/issues) (and is not due to the WSL extension).

If you're experiencing issues using other extensions remotely (for example, other extensions aren't loading or installing properly in a remote context), it's helpful to grab the log from the Remote Extension Host output channel (Output: Focus on Output View), and select Log (Remote Extension Host) from the dropdown.

> Note: If you only see Log (Extension Host), this is the local extension host, and the remote extension host didn't launch. This is because the log channel is created only after the log file is created, so if the remote extension host does not launch, the remote extension host log file was not created and is not shown in the Output view. This is still helpful information to include in your issue.

### Remote question and feedback resources

We have a variety of other remote resources:

* See [Remote Development FAQ](by-subject/vscode-docs/docs/vscode-docs-docs-remote-faq.md).
* Search on [Stack Overflow](https://stackoverflow.com/questions/tagged/vscode-remote).
* Add a [feature request](https://aka.ms/vscode-remote/feature-requests) or [report a problem](https://aka.ms/vscode-remote/issues/new).
