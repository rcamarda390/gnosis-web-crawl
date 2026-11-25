---
title: "Manage Jupyter Kernels in VS Code: Codespaces Jupyter Server"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/jupyter-kernel-management.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Manage Jupyter Kernels in VS Code: Codespaces Jupyter Server."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-jupyter-kernel-management.md
---

# Manage Jupyter Kernels in VS Code

> Source: https://code.visualstudio.com/docs/datascience/jupyter-kernel-management.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Manage Jupyter Kernels in VS Code: Codespaces Jupyter Server.

## Codespaces Jupyter Server

The Connect to Codespace category contains a special type of Jupyter server where you can use remote Jupyter servers powered by [GitHub Codespaces](https://docs.github.com/codespaces/overview), a cloud resource that you get [up to 60 hours free](https://github.com/features/codespaces) each month. To use the Codespaces Jupyter server:

1. Install the [GitHub Codespaces extension](https://marketplace.visualstudio.com/items?itemName=GitHub.codespaces).

    > Note: If you're on VS Code for the Web ([vscode.dev](https://vscode.dev) or [github.dev](https://github.dev)), this extension is already installed for you. Also ensure that the [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter) is also installed.

2. Go to the Command Palette (kb(workbench.action.showCommands)), select Codespaces: Sign In and follow the steps to sign into Codespaces.

3. Open the kernel picker by clicking on Select Kernel on the upper right-hand corner of your notebook, select Connect to Codespace.

    > Tip: If you don't see the Connect to Codespace option, go to the Command Palette (kb(workbench.action.showCommands)), select Developer: Reload Window to reload the window and try again.

It is not required, but you can also manage all your Codespaces and Codespaces Jupyter servers on the [GitHub Codespaces page](https://github.com/codespaces). To learn more, you can read the [GitHub Codespaces documentation](https://docs.github.com/codespaces/getting-started/understanding-the-codespace-lifecycle).

## Adding Kernel Options

If you do not have any Jupyter kernel or Python environment on your machine, VS Code can help you set up: go to the Command Palette (kb(workbench.action.showCommands)), select Python: Create Environment, and follow the prompts. You can also add additional ways to select kernels, by installing additional extensions like [Azure Machine Learning](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.vscode-ai).

More Kernel Sources

## Questions or feedback

You can add a [feature request](https://github.com/microsoft/vscode-jupyter/issues/new?assignees=&labels=feature-request&template=3_feature_request.md) or [report a problem](https://github.com/microsoft/vscode-jupyter/issues/new?assignees=&labels=bug&template=1_bug_report.md) by creating an issue in our repository, which is actively being monitored and managed by our engineering team.
