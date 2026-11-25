---
title: "Debugger Extension: Debugging Architecture of VS Code (cont. 1)"
category: api
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/api/extension-guides/debugger-extension.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Debugger Extension: Debugging Architecture of VS Code (cont. 1)."
relates_to:
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-debugger-extension.md
  - by-subject/vscode-docs/api/vscode-docs-api-extension-guides-debugger-extension-3.md
---

# Debugger Extension

> Source: https://code.visualstudio.com/api/extension-guides/debugger-extension.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Debugger Extension: Debugging Architecture of VS Code (cont. 1).

## Debugging Architecture of VS Code (cont. 1)

So in its most minimal form, a debugger extension is just a declarative contribution of a debug adapter implementation and the extension is basically a packaging container for the debug adapter without any additional code.

VS Code Debug Architecture 2

A more realistic debugger extension contributes many or all of the following declarative items to VS Code:

- List of languages supported by the debugger. VS Code enables the UI to set breakpoints for those languages.
- JSON schema for the debug configuration attributes introduced by the debugger. VS Code uses this schema to verify the configuration in the launch.json editor and provides IntelliSense. Please note that the JSON schema constructs $ref and definition are not supported.
- Default debug configurations for the initial launch.json created by VS Code.
- Debug configuration snippets that a user can add to a launch.json file.
- Declaration of variables that can be used in debug configurations.

You can find more information in [contributes.breakpoints](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) and [contributes.debuggers](by-subject/vscode-docs/api/vscode-docs-api-references-contribution-points.md) references.

In addition to the purely declarative contributions from above, the Debug Extension API enables this code-based functionality:

- Dynamically generated default debug configurations for the initial launch.json created by VS Code.
- Determine the debug adapter to use dynamically.
- Verify or modify debug configurations before they are passed to the debug adapter.
- Communicate with the debug adapter.
- Send messages to the debug console.

In the rest of this document we show how to develop a debugger extension.

## The Mock Debug Extension

Since creating a debug adapter from scratch is a bit heavy for this tutorial, we will start with a simple DA which we have created as an educational "debug adapter starter kit". It is called _Mock Debug_ because it does not talk to a real debugger, but mocks one. Mock Debug simulates a debugger and supports step, continue, breakpoints, exceptions, and variable access, but it is not connected to any real debugger.

Before delving into the development setup for mock-debug, let's first install a [pre-built version](https://marketplace.visualstudio.com/items/andreweinand.mock-debug)
from the VS Code Marketplace and play with it:

- Switch to the Extensions viewlet and type "mock" to search for the Mock Debug extension,
- "Install" and "Reload" the extension.

To try Mock Debug:

- Create a new empty folder mock test and open it in VS Code.
- Create a file readme.md and enter several lines of arbitrary text.
- Switch to the Run and Debug view (kb(workbench.view.debug)) and select the create a launch.json file link.
- VS Code will let you select a "debugger" in order to create a default launch configuration. Pick "Mock Debug".
- Press the green Start button and then kbstyle(Enter) to confirm the suggested file readme.md.

A debug session starts and you can "step" through the readme file, set and hit breakpoints, and run into exceptions (if the word exception appears in a line).

Mock Debugger running

Before using Mock Debug as a starting point for your own development, we recommend uninstalling the pre-built version first:

- Switch to the Extensions viewlet and click on the gear icon of the Mock Debug extension.
- Run the "Uninstall" action and then "Reload" the window.
