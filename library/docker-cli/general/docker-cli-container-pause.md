---
title: "docker container pause"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/pause
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container pause."
relates_to:
---

# docker container pause

> Source: https://docs.docker.com/reference/cli/docker/container/pause · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container pause.

Description: Pause all processes within one or more containers.

Usage: docker container pause CONTAINER [CONTAINER...]

Aliases: docker pause. An alias is a short or memorable alternative for a longer command.

## Description

The docker pause command suspends all processes in the specified containers. On Linux, this uses the freezer cgroup. Traditionally, when suspending a process the SIGSTOP signal is used, which is observable by the process being suspended. With the freezer cgroup the process is unaware, and unable to capture, that it is being suspended, and subsequently resumed. On Windows, only Hyper-V containers can be paused.

## Examples

```console
$ docker pause my_container
```
