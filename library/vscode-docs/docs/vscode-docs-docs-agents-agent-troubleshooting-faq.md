---
title: "GitHub Copilot frequently asked questions"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use GitHub Copilot frequently asked questions."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-agent-troubleshooting-faq-2.md
---

# GitHub Copilot frequently asked questions

> Source: https://code.visualstudio.com/docs/agents/agent-troubleshooting/faq.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GitHub Copilot frequently asked questions.

Find answers about GitHub Copilot access, usage, chat, agents, inline suggestions, and troubleshooting in Visual Studio Code.

## Can I use VS Code without signing in?

Yes. You don't need an account to use the core editor features in VS Code.

To use AI features, choose one of these access methods:

* Sign in with the GitHub account that has your GitHub Copilot plan. This provides the models, features, and usage allowances included with the plan.
* Configure a [bring-your-own-key model](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) for supported chat features without GitHub sign-in.

Some features, including inline suggestions, semantic search, and embeddings, require the GitHub Copilot service and aren't available through bring-your-own-key models.

If you don't want to use AI, you can continue using VS Code without signing in. To hide the built-in AI features, see [Remove AI features from VS Code](by-subject/vscode-docs/docs/vscode-docs-docs-setup-copilot.md).

## How can I get a Copilot subscription?

There are different ways to get access to GitHub Copilot:

| Type of User                   | Description |
|--------------------------------|-------------|
| Individual                     | <ul><li>Set up GitHub Copilot Free to explore basic functionality at no cost with a monthly allowance of inline suggestions and AI credits.</li><li>Sign up for a paid GitHub Copilot plan for more flexibility and access to premium features.</li><li>See [Setting up GitHub Copilot for yourself](https://docs.github.com/en/copilot/setting-up-github-copilot/setting-up-github-copilot-for-yourself) for all options. </li></ul> |
| Organization/Enterprise member | <ul><li>If you are a member of an organization or enterprise that has a subscription to GitHub Copilot, you can request access to Copilot by going to <https://github.com/settings/copilot> and requesting access under "Get Copilot from an organization."</li><li>See [Setting up GitHub Copilot for your organization](https://docs.github.com/en/copilot/setting-up-github-copilot/setting-up-github-copilot-for-your-organization) to enable Copilot for your organization.</li></ul> |

## What's the advantage of signing in with a GitHub account?

Signing in with a GitHub account that has access to GitHub Copilot has the following benefits:

* [Higher monthly AI credits allowance](https://docs.github.com/en/copilot/get-started/plans#comparing-copilot-plans)
* [Access to premium language models in chat](https://docs.github.com/en/copilot/reference/ai-models/supported-models#supported-ai-models-per-copilot-plan) beyond auto model selection
* [Bring your own model keys](by-subject/vscode-docs/docs/vscode-docs-docs-agent-customization-language-models.md) (BYOK) to access more models
* [Remote repository indexing and semantic code search](by-subject/vscode-docs/docs/vscode-docs-docs-agents-reference-workspace-context.md)
* [Copilot code review](https://docs.github.com/en/copilot/concepts/agents/code-review)
* [Copilot content exclusions](https://docs.github.com/en/copilot/how-tos/configure-content-exclusion/exclude-content-from-copilot)
* [Run tasks in cloud sessions](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-cloud-sandbox-sessions.md) feature(cloud-sessions) for managed remote execution.

Depending on your Copilot plan, you might have different levels of access and limits. See [GitHub Copilot plans](https://docs.github.com/en/copilot/get-started/plans) for more information.
