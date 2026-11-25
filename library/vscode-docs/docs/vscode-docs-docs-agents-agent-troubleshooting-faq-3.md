---
title: "GitHub Copilot frequently asked questions: Network and firewall configuration for Copilot"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use GitHub Copilot frequently asked questions: Network and firewall configuration for Copilot."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq-2.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq-4.md
---

# GitHub Copilot frequently asked questions

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitHub Copilot frequently asked questions: Network and firewall configuration for Copilot.

## Network and firewall configuration for Copilot

* Configure your firewall or proxy to permit the domains, ports, and protocols required by GitHub Copilot. See [Troubleshoot firewall settings for GitHub Copilot](https://docs.github.com/en/copilot/troubleshooting-github-copilot/troubleshooting-firewall-settings-for-github-copilot).

* If you use a corporate VPN or HTTP proxy, check whether Copilot can reach GitHub without connection or certificate errors. See [Troubleshoot network errors for GitHub Copilot](https://docs.github.com/en/copilot/troubleshooting-github-copilot/troubleshooting-network-errors-for-github-copilot).

To identify a failing connection, [collect network diagnostics](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md).

## My request is rate-limited

This error means that the service is temporarily limiting requests. A rate limit can occur even when your monthly AI credits allowance is not exhausted. Wait a few minutes and retry the request.

See [Rate limits for GitHub Copilot](https://docs.github.com/en/copilot/troubleshooting-github-copilot/rate-limits-for-github-copilot) for more information about rate limits and what to do if you are rate limited.

## Are there pre-release builds of the Copilot extensions?

Yes, you can switch to the pre-release (nightly) version of a Copilot extension to try the latest features and fixes. From the Extensions view, right-click or select the gear icon to bring up the context menu, and then select Switch to Pre-Release Version:

Extensions view context menu with Switch to Pre-Release Version option

You can tell if you're running a pre-release version by the "Pre-release" badge in the extension details:

Pre-release version of the GitHub Copilot extension

## Inline suggestions

### How do I enable or disable inline suggestions?

You can enable or disable inline suggestions in VS Code by using the checkboxes in the Copilot status dashboard from the VS Code Status Bar. You can enable or disable inline suggestions globally or for the file type of the active editor.

Screenshot showing the VS Code status bar, highlighting the Copilot icon that indicates Copilot is active.

Alternatively, use the setting(github.copilot.enable) and setting(github.copilot.nextEditSuggestions.enabled) settings to enable or disable inline suggestions and next edit suggestions, respectively. You can configure these settings at the workspace or user level.

### Inline suggestions are not working in the editor

* Verify that GitHub Copilot is not turned off globally or for this language.
* Verify that your GitHub Copilot subscription is active and detected.
* Verify that your network settings permit connectivity to GitHub Copilot.
* Verify that you have not reached the inline suggestions limit for the month with the [Copilot Free plan](https://docs.github.com/en/copilot/how-tos/manage-your-account/get-started-with-a-copilot-plan).

If these checks pass, [view the GitHub Copilot logs](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md).

## Chat features aren't working for me

Check the following requirements:

* Run Code: Check for Updates to update Visual Studio Code.
* If you use a Copilot plan, verify that VS Code is signed in with the GitHub account that has the active plan.
* If you use a bring-your-own-key model, verify the model provider configuration. Some chat features still require the GitHub Copilot service.
* Check the Copilot status dashboard for an exhausted AI credits allowance. If the request reports a temporary rate limit, wait a few minutes and retry it.
* Check your network and firewall configuration.

If these checks pass, follow the [symptom-based troubleshooting steps](by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-troubleshooting.md).
