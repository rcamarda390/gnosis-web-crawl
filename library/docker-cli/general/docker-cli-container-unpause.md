---
title: "docker container unpause"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/unpause
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container unpause."
relates_to:
---

# docker container unpause

> Source: https://docs.docker.com/reference/cli/docker/container/unpause · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container unpause.

Description: Unpause all processes within one or more containers.

Usage: docker container unpause CONTAINER [CONTAINER...]

Aliases: docker unpause. An alias is a short or memorable alternative for a longer command.

## Description

The docker unpause command un-suspends all processes in the specified containers. On Linux, it does this using the freezer cgroup.

## Examples

```console
$ docker unpause my_container
my_container
```
