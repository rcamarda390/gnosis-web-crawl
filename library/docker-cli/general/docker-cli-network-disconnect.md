---
title: "docker network disconnect"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/network/disconnect
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker network disconnect."
relates_to:
---

# docker network disconnect

> Source: https://docs.docker.com/reference/cli/docker/network/disconnect · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker network disconnect.

Description: Disconnect a container from a network.

Usage: docker network disconnect [OPTIONS] NETWORK CONTAINER

## Description

Disconnects a container from a network. The container must be running to disconnect it from the network.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -f, --force |  | Force the container to disconnect from a network |

## Examples

```console
$ docker network disconnect multi-host-network container1
```
