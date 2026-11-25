---
title: "Configure debugging in Visual Studio Code: Automatically open a URI when debugging a server program"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/debugtest/debugging-configuration.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Configure debugging in Visual Studio Code: Automatically open a URI when debugging a server program."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging-configuration-3.md
---

# Configure debugging in Visual Studio Code

> Source: https://code.visualstudio.com/docs/debugtest/debugging-configuration.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Configure debugging in Visual Studio Code: Automatically open a URI when debugging a server program.

## Automatically open a URI when debugging a server program

Use serverReadyAction to open or debug a URI after a server reports that it is ready. The action matches program output with a regular expression and uses a capture group to construct the URI:

```json
{
    "type": "node",
    "request": "launch",
    "name": "Launch Server",
    "program": "${workspaceFolder}/app.js",
    "serverReadyAction": {
        "pattern": "listening on port ([0-9]+)",
        "uriFormat": "http://localhost:%s",
        "action": "openExternally"
    }
}
```

In this example:

* pattern matches output such as listening on port 3000 and captures the port number.
* uriFormat replaces the first %s with the captured value.
* action opens the resulting URI in the system's default application.

The default pattern matches common messages that contain an HTTP or HTTPS URI or port number. When you omit uriFormat, an all-digit port capture uses http://localhost:%s, so 3000 becomes http://localhost:3000. A captured complete URI uses %s and remains unchanged, so https://localhost:5001 stays https://localhost:5001. If you supply a nonempty uriFormat, it overrides the inferred format.

#### Trigger debugging via Microsoft Edge or Chrome

Set action to debugWithEdge or debugWithChrome to start a browser debugging session. You can also set webRoot, which defaults to ${workspaceFolder}.

#### Triggering an arbitrary launch config

Set action to startDebugging to start another launch configuration after the pattern matches. Use name to reference a configuration in the same file or workspace folder. For configurations that require more control, use the config property to define the configuration inline.

<video src="images/debugging/server-ready.mp4" title="Video showing a server-ready action opening an application after the debug target starts." autoplay loop controls muted></video>

## Redirect input/output to/from the debug target

Input and output behavior depends on the debugger and runtime. There is no redirection syntax that works for every debug configuration.

Use one of these approaches:

* Set the debugger-specific console property to integratedTerminal or externalTerminal when the application needs interactive standard input.
* Start the application manually in a terminal with the required shell redirection and debug options. Then run an attach configuration to connect the debugger to that process.

Passing shell operators such as < or > in args usually passes them as literal application arguments. It redirects input or output only when the debugger explicitly runs the target through a shell.

## Troubleshoot launch configurations

### No configurations appear

Check that:

* A folder or workspace is open.
* .vscode/launch.json contains a valid configurations array.
* The debugger extension for the configuration's type is installed and active.
* The configuration does not set presentation.hidden to true.

### A configuration has red squiggles

Hover over the highlighted property to view the validation message. Confirm that the property is supported for the selected type and request. Properties from one debugger do not automatically work with another debugger.

### A configuration does not start the expected application

Verify the program, cwd, args, environment variables, and any preLaunchTask. For an attach configuration, confirm that the target process is already running in debug mode and that connection details such as the port match.

## Next steps

* [Debug code in Visual Studio Code](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-debugging.md) - Work with breakpoints, step controls, variables, and the Debug Console.
* [Integrate tasks with debugging](by-subject/vscode-docs/docs/vscode-docs-docs-debugtest-tasks.md) - Configure build or preparation tasks for a debug workflow.
* [Variables reference](by-subject/vscode-docs/docs/vscode-docs-docs-reference-variables-reference.md) - Review variables available in launch.json and tasks.json.
