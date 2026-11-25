---
title: "docker container port"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/port
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container port."
relates_to:
---

# docker container port

> Source: https://docs.docker.com/reference/cli/docker/container/port · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container port.

Description: List port mappings or a specific mapping for the container.

Usage: docker container port CONTAINER [PRIVATE_PORT[/PROTO]]

Aliases: docker port. An alias is a short or memorable alternative for a longer command.

## Description

List port mappings or a specific mapping for the container.

## Examples

### Show all mapped ports

You can find out all the ports mapped by not specifying a PRIVATE_PORT, or just a specific mapping:

```console
$ docker port test

7890/tcp -> 0.0.0.0:4321
9876/tcp -> 0.0.0.0:1234

$ docker port test 7890/tcp

0.0.0.0:4321

$ docker port test 7890/udp

2014/06/24 11:53:36 Error: No public port '7890/udp' published for test

$ docker port test 7890

0.0.0.0:4321
```
