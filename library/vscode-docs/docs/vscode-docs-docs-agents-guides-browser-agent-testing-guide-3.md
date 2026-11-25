---
title: "Build and validate a web app with browser tools: Apply the workflow to your web app"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/agents/guides/browser-agent-testing-guide.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Build and validate a web app with browser tools: Apply the workflow to your web app."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-browser-agent-testing-guide.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-browser-agent-testing-guide-2.md
---

# Build and validate a web app with browser tools

> Source: https://code.visualstudio.com/docs/agents/guides/browser-agent-testing-guide.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Build and validate a web app with browser tools: Apply the workflow to your web app.

## Apply the workflow to your web app

For an existing project, give the agent the development-server command, app URL, a focused user journey, and expected results. Specify whether it should only report failures or also fix them.

If a flow needs an existing browser session, [share a page with the agent](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md). Sharing gives access to that page's current session, including its sign-in state. Use a test account and disposable data for actions that submit forms or change stored data.

Other useful checks include:

* Forms: test valid and invalid input, error messages, and successful submission.
* Responsive layouts: compare navigation and content at specified desktop and mobile viewport sizes.
* Accessibility: investigate labels, headings, and keyboard interactions. Agent checks aren't a complete accessibility audit; include manual keyboard and assistive-technology testing.

For browser capabilities, session isolation, and privacy controls, see [Use browser tools with agents](by-subject/vscode-docs/docs/vscode-docs-docs-agents-run-browser-tools.md).

## Next steps

* Use [test-driven development](by-subject/vscode-docs/docs/vscode-docs-docs-agents-guides-test-driven-development-guide.md) to define behavior before implementation.
* Learn how to [attach browser elements, screenshots, and console output to chat](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-integrated-browser.md).
