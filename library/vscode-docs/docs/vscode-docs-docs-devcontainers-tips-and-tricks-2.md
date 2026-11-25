---
title: "Dev Containers Tips and Tricks: Docker Desktop for Windows tips (cont. 1)"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Dev Containers Tips and Tricks: Docker Desktop for Windows tips (cont. 1)."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks-3.md
---

# Dev Containers Tips and Tricks

> Source: https://code.visualstudio.com/docs/devcontainers/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dev Containers Tips and Tricks: Docker Desktop for Windows tips (cont. 1).

## Docker Desktop for Windows tips (cont. 1)

1. Use an AD domain account or local administrator account when sharing drives. Do not use an AAD (email-based) account. AAD (email-based) accounts have well-known issues, as documented in Docker [issue #132](https://github.com/docker/for-win/issues/132) and [issue #1352](https://github.com/docker/for-win/issues/1352). If you must use an AAD account, create a separate local administrator account on your machine that you use purely for the purpose of sharing drives. Follow  the [steps in this blog post](https://blogs.msdn.microsoft.com/stevelasker/2016/06/14/configuring-docker-for-windows-volumes/) to get everything set up.

2. Stick with alphanumeric passwords to avoid drive sharing problems. When asked to share your drives on Windows, you will be prompted for the username and password of an account with admin privileges on the machine. If you are warned about an incorrect username or password, this may be due to special characters in the password. For example, !, [ and ] are known to cause issues. Change your password to alphanumeric characters to resolve. See this issue about [Docker volume mounting problems](https://github.com/moby/moby/issues/23992#issuecomment-234979036) for details.

3. Use your Docker ID to sign in to Docker (not your email). The Docker CLI only supports using your Docker ID, so using your email can cause problems. See Docker [issue #935](https://github.com/docker/hub-feedback/issues/935#issuecomment-300361781) for details.

If you are still having trouble, see the [Docker Desktop for Windows troubleshooting guide](https://docs.docker.com/docker-for-windows/troubleshoot/#volumes).

## Enabling file sharing in Docker Desktop

The VS Code [Dev Containers](https://aka.ms/vscode-remote/download/containers) extension can only automatically mount your source code into a container if your code is in a folder or drive shared with Docker. If you open a dev container from a non-shared location, the container will successfully start but the workspace will be empty.

Note that this step is not required with [Docker Desktop's WSL 2 engine](https://aka.ms/vscode-remote/containers/docker-wsl2).

To change Docker's drive and folder sharing settings:

Windows:

1. Right-click on the Docker task bar item and select Settings.
2. Go to Resources > File Sharing and check the drive(s) where your source code is located.
3. If you see a message about your local firewall blocking the sharing action, see [this Docker KB article](https://success.docker.com/article/error-a-firewall-is-blocking-file-sharing-between-windows-and-the-containers) for next steps.

macOS:

1. Click on the Docker menu bar item and select Preferences.
2. Go to Resources > File Sharing. Confirm that the folder containing your source code is under one of the shared folders listed.
