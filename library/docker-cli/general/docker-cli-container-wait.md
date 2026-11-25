---
title: "docker container wait"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/wait
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container wait."
relates_to:
---

# docker container wait

> Source: https://docs.docker.com/reference/cli/docker/container/wait · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container wait.

Description: Block until one or more containers stop, then print their exit codes.

Usage: docker container wait CONTAINER [CONTAINER...]

Aliases: docker wait. An alias is a short or memorable alternative for a longer command.

## Description

Block until one or more containers stop, then print their exit codes.

## Examples

Start a container in the background:

```console
$ docker run -dit --name=my_container ubuntu bash
```

Run docker wait, which should block until the container exits:

```console
$ docker wait my_container
```

In another terminal, stop the first container. The docker wait command above returns the exit code:

```console
$ docker stop my_container
```

This is the same docker wait command from above, but it now exits, returning 0:

```console
$ docker wait my_container

0
```
