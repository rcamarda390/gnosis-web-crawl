---
title: "Python debugging in VS Code: Local script debugging"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/python/debugging.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Python debugging in VS Code: Local script debugging."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-3.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-python-debugging-5.md
---

# Python debugging in VS Code

> Source: https://code.visualstudio.com/docs/python/debugging.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Python debugging in VS Code: Local script debugging.

## Local script debugging

There may be instances where you need to debug a Python script that's invoked locally by another process. For example, you may be debugging a web server that runs different Python scripts for specific processing jobs. In such cases, you need to attach the VS Code debugger to the script once it's been launched:

1. Run VS Code, open the folder or workspace containing the script, and create a launch.json for that workspace if one doesn't exist already.

1. In the script code, add the following and save the file:

    ```python
    import debugpy

    # 5678 is the default attach port in the VS Code debug configurations. Unless a host and port are specified, host defaults to 127.0.0.1
    debugpy.listen(5678)
    print("Waiting for debugger attach")
    debugpy.wait_for_client()
    debugpy.breakpoint()
    print('break on this line')
    ```

1. Open a terminal using Terminal: Create New Terminal, which activates the script's selected environment.

1. In the terminal, install the debugpy package.

1. In the terminal, start Python with the script, for example, python3 myscript.py. You should see the "Waiting for debugger attach" message that's included in the code, and the script halts at the debugpy.wait_for_client() call.

1. Switch to the Run and Debug view (kb(workbench.view.debug)), select the appropriate configuration from the debugger dropdown list, and start the debugger.

1. The debugger should stop on the debugpy.breakpoint() call, from which point you can use the debugger normally. You also have the option of setting other breakpoints in the script code using the UI instead of using debugpy.breakpoint().

## Remote script debugging with SSH

Remote debugging allows you to step through a program locally within VS Code while it runs on a remote computer. It is not necessary to install VS Code on the remote computer. For added security, you may want or need to use a secure connection, such as SSH, to the remote computer when debugging.

> Note: On Windows computers, you may need to install [Windows 10 OpenSSH](https://learn.microsoft.com/windows-server/administration/openssh/openssh_install_firstuse) to have the ssh command.

The following steps outline the general process to set up an SSH tunnel. An SSH tunnel allows you to work on your local machine as if you were working directly on the remote in a more secure manner than if a port was opened for public access.

On the remote computer:

1. Enable port forwarding by opening the sshd_config config file (found under /etc/ssh/ on Linux and under %programfiles(x86)%/openssh/etc on Windows) and adding or modifying the following setting:

    ```
    AllowTcpForwarding yes
    ```

   > Note: The default for AllowTcpForwarding is yes, so you might not need to make a change.

1. If you had to add or modify AllowTcpForwarding, restart the SSH server. On Linux/macOS, run sudo service ssh restart; on Windows, run services.msc, select OpenSSH or sshd in the list of services, and select Restart.

On the local computer:

1. Create an SSH tunnel by running ssh -2 -L sourceport:localhost:destinationport -i identityfile user@remoteaddress, using a selected port for destinationport and the appropriate username and the remote computer's IP address in user@remoteaddress. For example, to use port 5678 on IP address 1.2.3.4, the command would be ssh -2 -L 5678:localhost:5678 -i identityfile user@1.2.3.4. You can specify the path to an identity file, using the -i flag.

1. Verify that you can see a prompt in the SSH session.
