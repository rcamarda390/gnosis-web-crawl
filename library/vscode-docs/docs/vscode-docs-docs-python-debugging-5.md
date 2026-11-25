---
title: "Python debugging in VS Code: Remote script debugging with SSH (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python debugging in VS Code: Remote script debugging with SSH (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-6.md
---

# Python debugging in VS Code

> Source: https://code.visualstudio.com/docs/python/debugging.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python debugging in VS Code: Remote script debugging with SSH (cont. 1).

## Remote script debugging with SSH (cont. 1)

1. In your VS Code workspace, create a configuration for remote debugging in your launch.json file, setting the port to match the port used in the ssh command and the host to localhost. You use localhost here because you've set up the SSH tunnel.

    ```json
    {
        "name": "Python Debugger: Attach",
        "type": "debugpy",
        "request": "attach",
        "port": 5678,
        "host": "localhost",
        "pathMappings": [
            {
                "localRoot": "${workspaceFolder}", // Maps C:\Users\user1\project1
                "remoteRoot": "."                  // To current working directory ~/project1
            }
        ]
    }
    ```

Starting debugging

Now that an SSH tunnel has been set up to the remote computer, you can begin your debugging.

1. Both computers: make sure that identical source code is available.

1. Both computers: install debugpy.

1. Remote computer: there are two ways to specify how to attach to the remote process.

   1. In the source code, add the following lines, replacing address with the remote computer's IP address and port number (IP address 1.2.3.4 is shown here for illustration only).

        ```python
        import debugpy

        # Allow other computers to attach to debugpy at this IP address and port.
        debugpy.listen(('1.2.3.4', 5678))

        # Pause the program until a remote debugger is attached
        debugpy.wait_for_client()
        ```

        The IP address used in listen should be the remote computer's private IP address. You can then launch the program normally, causing it to pause until the debugger attaches.

   1. Launch the remote process through debugpy, for example:

       ```bash
       python3 -m debugpy --listen 1.2.3.4:5678 --wait-for-client -m myproject
       ```

## Remote script debugging with SSH (cont. 2)

       This starts the package myproject using python3, with the remote computer's private IP address of 1.2.3.4 and listening on port 5678 (you can also start the remote Python process by specifying a file path instead of using -m, such as ./hello.py).

1. Local computer: Only if you modified the source code on the remote computer as outlined above, then in the source code, add a commented-out copy of the same code added on the remote computer. Adding these lines makes sure that the source code on both computers matches line by line.

    ```python
    #import debugpy

    # Allow other computers to attach to debugpy at this IP address and port.
    #debugpy.listen(('1.2.3.4', 5678))

    # Pause the program until a remote debugger is attached
    #debugpy.wait_for_client()
    ```

1. Local computer: switch to the Run and Debug view (kb(workbench.view.debug)) in VS Code, select the Python Debugger: Attach configuration

1. Local computer: set a breakpoint in the code where you want to start debugging.

1. Local computer: start the VS Code debugger using the modified Python Debugger: Attach configuration and the Start Debugging button. VS Code should stop on your locally set breakpoints, allowing you to step through the code, examine variables, and perform all other debugging actions. Expressions that you enter in the Debug Console are run on the remote computer as well.

    Text output to stdout, as from print statements, appears on both computers. Other outputs, such as graphical plots from a package like matplotlib, however, appear only on the remote computer.

1. During remote debugging, the debugging toolbar appears as below:

Debugging toolbar during remote debugging

## Remote script debugging with SSH (cont. 3)

    On this toolbar, the disconnect button (kb(workbench.action.debug.stop)) stops the debugger and allows the remote program to run to completion. The restart button (kb(workbench.action.debug.restart)) restarts the debugger on the local computer but does not restart the remote program. Use the restart button only when you've already restarted the remote program and need to reattach the debugger.
