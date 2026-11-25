---
title: "Create a Dev Container: Using localhost in Docker Compose"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Create a Dev Container: Using localhost in Docker Compose."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container-7.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-create-dev-container-9.md
---

# Create a Dev Container

> Source: https://code.visualstudio.com/docs/devcontainers/create-dev-container.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Create a Dev Container: Using localhost in Docker Compose.

## Using localhost in Docker Compose

You can add other services to your docker-compose.yml file as described in [Docker's documentation](https://docs.docker.com/compose/compose-file/#service-configuration-reference). However, if you want anything running in this service to be available in the container on localhost, or want to forward the service locally, be sure to add this line to the service config:

```yaml
# Runs the service on the same network as the database container, allows "forwardPorts" in devcontainer.json function.
network_mode: service:db
```

You can see an example of network_mode: service:db in the [Node.js and MongoDB example dev container](https://github.com/devcontainers/templates/tree/main/src/javascript-node-mongo).

## Extend your Docker Compose file for development

Referencing an existing deployment / non-development focused docker-compose.yml has some potential downsides.

For example:

* Docker Compose will shut down a container if its entry point shuts down. This is problematic for situations where you are debugging and need to restart your app on a repeated basis.
* You also may not be mapping the local filesystem into the container or exposing ports to other resources like databases you want to access.
* You may want to copy the contents of your local .ssh folder into the container or set the ptrace options described above in Use Docker Compose.

You can solve these and other issues like them by extending your entire Docker Compose configuration with [multiple docker-compose.yml files](https://docs.docker.com/compose/extends/#multiple-compose-files) that override or supplement your primary one.

For example, consider this additional .devcontainer/docker-compose.extend.yml file:

```yaml
version: '3'
services:
  your-service-name-here:
    volumes:
      # Mounts the project folder to '/workspace'. While this file is in .devcontainer,
      # mounts are relative to the first file in the list, which is a level up.
      - .:/workspace:cached

    # [Optional] Required for ptrace-based debuggers like C++, Go, and Rust
    cap_add:
      - SYS_PTRACE
    security_opt:
      - seccomp:unconfined

    # Overrides default command so things don't shut down after the process ends.
    command: /bin/sh -c "while sleep 1000; do :; done"
```

This same file can provide additional settings, such as port mappings, as needed. To use it, reference your original docker-compose.yml file in addition to .devcontainer/docker-compose.extend.yml in a specific order:
