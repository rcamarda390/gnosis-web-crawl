---
title: "Container Tools Tips and Tricks: The extension does not find Docker on a remote machine"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/containers/troubleshooting.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-10-12"
task: "Use Container Tools Tips and Tricks: The extension does not find Docker on a remote machine."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-containers-troubleshooting.md
---

# Container Tools Tips and Tricks

> Source: https://code.visualstudio.com/docs/containers/troubleshooting.md · Verified against: code.visualstudio.com snapshot 2026-10-12 · Last reviewed: 2026-11-25 · Task: Use Container Tools Tips and Tricks: The extension does not find Docker on a remote machine.

## The extension does not find Docker on a remote machine

Error message "Failed to connect. Is Docker installed and running?"

1. Make sure Docker engine is installed on the remote machine and that Docker CLI works (run docker ps from the terminal and ensure it does not return any errors).
2. If you are using a remote development environment (remote machine via SSH, WSL subsystem, GitHub Codespace), make sure the Container Tools extension is installed remotely as well as locally.

## Invalid URL errors

If you have a need to connect to a remote Docker daemon, we recommend using Docker contexts instead of a containers.environment attribute in the settings. Check out this guide to learn how to [create and use a context](https://docs.docker.com/engine/context/working-with-contexts/) to communicate with a remote Docker daemon.

If you still need to override the Docker context you are currently using, make sure your DOCKER_HOST environment variable or containers.environment.DOCKER_HOST attribute includes a protocol in the URL (for example, ssh://myuser@mymachine or tcp://1.2.3.4).

> Note: Keep in mind that your containers.environment.DOCKER_HOST attribute will override your Docker context and the DOCKER_HOST environment variable will override both the containers.environment.DOCKER_HOST attribute and your Docker context.

> Tip: In Powershell you can change your Docker environment variable with $ENV:DOCKER_HOST = 'ssh://username@1.2.3.4'

## Questions and feedback

We love your feedback! If you have any ideas or suggestions, [report an issue](https://github.com/microsoft/vscode-containers/issues/new).
