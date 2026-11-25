---
title: "Jupyter Notebooks on the web"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/datascience/notebooks-web.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Jupyter Notebooks on the web."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-datascience-notebooks-web-2.md
---

# Jupyter Notebooks on the web

> Source: https://code.visualstudio.com/docs/datascience/notebooks-web.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Jupyter Notebooks on the web.

Visual Studio Code supports working with [Jupyter Notebooks](https://jupyter-notebook.readthedocs.io/en/latest/) on the desktop, and extends to various browser-based platforms like [GitHub Codespaces](https://github.com/features/codespaces) and [VS Code for the Web](by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web.md).

Using these browser-based platforms enables you to work on your notebooks (and beyond!) without having to install anything on your machine. You can read more about each of options and how to get started below:

- Jupyter notebooks on GitHub Codespaces
- Remote tunneling with VS Code Server on VS Code for the Web
- Connect to a remote Jupyter server on VS Code for the Web

## Jupyter notebooks on Codespaces

Developing Jupyter notebooks in VS Code can be done entirely through a web-based interface using [GitHub Codespaces](https://github.com/features/codespaces), a cloud-hosted development environment that is secure and configurable with free compute resources (more on Codespaces [monthly usage quotas](https://docs.github.com/billing/managing-billing-for-github-codespaces/about-billing-for-github-codespaces)). This means you can take advantage of all VS Code functionalities, including Jupyter notebooks support, without installing anything on your machine. To get started quickly:

1. Navigate to [https://github.com/codespaces](https://github.com/codespaces).
2. Under Explore quick start templates, select Use this template for Jupyter Notebook. If you don't see the Jupyter Notebook template, select See all and search for the template.

Use Codespaces Jupyter Notebook Template

3. That's it! A codespace will be created for you to get started!

   > Tip: You can customize your project by committing [configuration files](https://docs.github.com/codespaces/setting-up-your-project-for-codespaces/introduction-to-dev-containers) to your repository (often known as Configuration-as-Code), which creates a repeatable codespace configuration for all users of your project. You can also see examples of predefined configurations on the [devcontainers/images repository](https://github.com/devcontainers/images/tree/main/src) to use and/or amend as needed for your project.

## Jupyter notebooks on VS Code for the Web

You can also use [VS Code for the Web](by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-web.md) by going to [https://vscode.dev](https://vscode.dev) or [https://github.dev](https://github.dev) (available by typing '.' when viewing a repo on GitHub). With VS Code for the Web, you have two options to connect to the following types of kernels for your notebook:

1. Remote tunneling with VS Code Server
2. Connect to a remote Jupyter server

## Remote tunneling with VS Code Server

You can securely connect to a remote machine without the requirement of SSH by installing the [VS Code Server](by-subject/vscode-docs/docs/vscode-docs-docs-remote-vscode-server.md) on your remote machine and accessing it through VS Code for the Web (you can also connect to the server on VS Code Desktop). To do so:

1. Install the code [CLI](https://code.visualstudio.com/download) on your remote machine.

   > Note: You can skip this step if VS Code Desktop is already installed on the remote machine as the code CLI is built into VS Code Desktop.

2. Create a [secure tunnel](by-subject/vscode-docs/docs/vscode-docs-docs-remote-tunnels.md) with the tunnel command: code tunnel (you can also run code-insiders tunnel if you wish to use the [daily release](https://code.visualstudio.com/insiders) of VS Code) and follow the prompts to grant access to the server. This will download and start the VS Code Server on your remote machine and then create a tunnel to it.
3. Use the CLI's output vscode.dev URL tied to this remote machine, such as<br>https://vscode.dev/tunnel/<machine_name>/<folder_name><br>for access to this remote machine on any client.
4. Open a notebook file and select any Jupyter kernel or Python environment to run your code.
