---
title: "Dev Containers Tips and Tricks: Resolving Docker Hub sign in errors when an email is used"
category: docs
audience: agent
tags: ["vscode-docs"]
source_url: https://code.visualstudio.com/docs/devcontainers/tips-and-tricks.md
last_reviewed: 2026-11-25
verified_against: "code.visualstudio.com snapshot 2026-11-25"
task: "Use Dev Containers Tips and Tricks: Resolving Docker Hub sign in errors when an email is used."
relates_to:
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks-4.md
  - by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-tips-and-tricks-6.md
---

# Dev Containers Tips and Tricks

> Source: https://code.visualstudio.com/docs/devcontainers/tips-and-tricks.md · Verified against: code.visualstudio.com snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Dev Containers Tips and Tricks: Resolving Docker Hub sign in errors when an email is used.

## Resolving Docker Hub sign in errors when an email is used

The Docker CLI only supports using your Docker ID, so using your email to sign in can cause problems. See Docker [issue #935](https://github.com/docker/hub-feedback/issues/935#issuecomment-300361781) for details.

As a workaround, use your Docker ID to sign in to Docker rather than your email.

## High CPU utilization of Hyperkit on macOS

There is [known issue with Docker for Mac](https://github.com/docker/for-mac/issues/1759) that can drive high CPU spikes. In particular, high CPU usage occurring when watching files and building. If you see high CPU usage for com.docker.hyperkit in Activity Monitor while very little is going on in your dev container, you are likely hitting this issue. Follow the [Docker issue](https://github.com/docker/for-mac/issues/1759) for updates and fixes.

## Using an SSH tunnel to connect to a remote Docker host

The [Develop inside a container on a remote Docker Machine or SSH host](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md) article covers how to set up VS Code when working with a remote Docker host. This is often as simple as setting the [Container Tools extension](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers) containers.environment property in settings.json or the DOCKER_HOST environment variable to an ssh:// or tcp:// URI.

However, you may run into situations where this does not work in your environment due to SSH configuration complexity or other limitations. In this case, an SSH tunnel can be used as a fallback.

## Using an SSH tunnel as a fallback option

You can set up an SSH tunnel and forward the Docker socket from your remote host to your local machine.

Follow these steps:

1. Install an [OpenSSH compatible SSH client](by-subject/vscode-docs/docs/vscode-docs-docs-remote-troubleshooting.md).

2. Update the [Container Tools extension](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-containers)  containers.environment property in your user or workspace settings.json as follows:

    ```json
    "containers.environment": {
        "DOCKER_HOST": "tcp://localhost:23750"
    }
    ```

3. Run the following command from a local terminal / PowerShell (replacing user@hostname with the remote user and hostname / IP for your server):

    ```bash
    ssh -NL localhost:23750:/var/run/docker.sock user@hostname
    ```

VS Code will now be able to [attach to any running container](by-subject/vscode-docs/docs/vscode-docs-docs-devcontainers-attach-container.md) on the remote host. You can also [use specialized, local devcontainer.json files to create / connect to a remote dev container](https://code.visualstudio.com/remote/advancedcontainers/develop-remote-host.md#converting-an-existing-or-pre-defined-devcontainerjson).

Once you are done, press kbstyle(Ctrl+C) in the terminal / PowerShell to close the tunnel.

> Note: If the ssh command fails, you may need to AllowStreamLocalForwarding on your SSH host.
>
> 1. Open /etc/ssh/sshd_config in an editor  (like Vim, nano, or Pico) on the SSH host (not locally).
> 2. Add the setting  AllowStreamLocalForwarding yes.
> 3. Restart the SSH server (on Ubuntu, run sudo systemctl restart sshd).
> 4. Retry.

## Persisting user profile

You can use the mounts property to persist the user profile (to keep things like shell history) in your dev container across rebuilds.

```json
    "mounts": [
        "source=profile,target=/root,type=volume",
        "target=/root/.vscode-server,type=volume"
    ],
```

The above code first creates a named volume called profile mounted to /root, which will survive a rebuild. It next creates an anonymous volume mounted to /root/.vscode-server that gets destroyed on rebuild, which allows VS Code to reinstall extensions and dotfiles.
