---
title: "Remote development in WSL: Run in WSL"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/remote/wsl-tutorial.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Remote development in WSL: Run in WSL."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-tutorial.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-remote-wsl-tutorial-3.md
---

# Remote development in WSL

> Source: https://code.visualstudio.com/docs/remote/wsl-tutorial.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Remote development in WSL: Run in WSL.

## Run in WSL

In the WSL terminal, make sure you are in the helloWorld folder, and type in 'code .' to launch Visual Studio Code. The '.' argument tells VS Code to open the current folder. If you use the [Insiders](https://code.visualstudio.com/insiders) version of VS Code, you will have to run 'code-insiders .' instead.

> Note: If this command does not work, you may need to restart your terminal, or you may not have added VS Code to your path when it was installed.

launch VS Code

The first thing you'll see is a message about "Installing VS Code Server" (the c7d83e57… number is the version of the VS Code Server that matches the client-side tools you just installed). VS Code is installing a small server on the Linux side that the desktop VS Code will then talk to. That server will then install and host extensions in WSL, so that they run in the context of the tools and frameworks installed in WSL. In other words, your language extensions will run against the tools and frameworks installed in WSL, not against what is installed on the Windows side, as it should for the proper development experience.

The next thing that happens is VS Code will start and open the helloWorld folder. You may see a quick notification telling you that VS Code is connecting to WSL, and you may be prompted to allow access to the Node.js-based server.

installing vscode server

Now, when you hover over hello.py, you get the proper Linux path.

show hello.py Linux path

### Integrated Terminal

Run Terminal > New Terminal (kb(workbench.action.terminal.toggleTerminal)) to open a new terminal instance.

new terminal in WSL

You'll start a new instance of the bash shell in WSL, again from VS Code running on Windows.

Tip: In the lower left corner of the Status Bar, you can see that you're connected to your WSL: Ubuntu instance.

WSL extension Status bar

## Installing the Python extension (and additional tools)

Click on hello.py to open it for editing. You will be prompted with an extension recommendation, in this case to install the [Microsoft Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python) extension, which will give you rich editing and debugging experiences. Go ahead and select Install and reload if prompted.

Python extension recommendation

To prove that the extension is installed in WSL, open the Extensions view again (kb(workbench.view.extensions)). You will see a section titled WSL: Ubuntu – Installed, and you can see any extensions that are installed on the WSL side.

WSL installed extensions

To add linting, install a linter extension such as [Pylint](https://marketplace.visualstudio.com/items?itemName=ms-python.pylint). Linters show errors and warnings in source code. For more information about the available linter extensions, see [Linting Python](by-subject/vscode-docs/docs/vscode-docs-docs-python-linting.md).

Now, when you edit your code, you get rich colorization and completions.

Python IntelliSense

After you install the linter extension, linting errors and warnings appear on the file when you save it (kb(workbench.action.files.save)).

Screenshot showing linting errors and warnings in the editor.
