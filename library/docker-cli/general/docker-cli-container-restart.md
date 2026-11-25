---
title: "docker container restart"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/restart
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container restart."
relates_to:
---

# docker container restart

> Source: https://docs.docker.com/reference/cli/docker/container/restart · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container restart.

Description: Restart one or more containers.

Usage: docker container restart [OPTIONS] CONTAINER [CONTAINER...]

Aliases: docker restart. An alias is a short or memorable alternative for a longer command.

## Description

Restart one or more containers.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -s, --signal |  | Signal to send to the container |
| -t, --timeout |  | Seconds to wait before killing the container |

## Examples

```console
$ docker restart my_container
```

### Stop container with signal (-s, --signal)

The --signal flag sends the system call signal to the container to exit. This signal can be a signal name in the format SIG<NAME>, for instance SIGKILL, or an unsigned number that matches a position in the kernel's syscall table, for instance 9. Refer to signal(7) for available signals.

The default signal to use is defined by the image's StopSignal, which can be set through the STOPSIGNAL Dockerfile instruction when building the image, or configured using the --stop-signal option when creating the container. If no signal is configured for the container, SIGTERM is used as default.

### Stop container with timeout (-t, --timeout)

The --timeout flag sets the number of seconds to wait for the container to stop after sending the pre-defined system call signal. If the container does not exit after the timeout elapses, it's forcibly killed with a SIGKILL signal.

If you set --timeout to -1, no timeout is applied, and the daemon waits indefinitely for the container to exit.

The default timeout can be specified using the --stop-timeout option when creating the container. If no default is configured for the container, the daemon determines the default, which is 10 seconds for Linux containers, and 30 seconds for Windows containers.
