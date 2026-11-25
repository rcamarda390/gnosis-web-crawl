---
title: "docker network rm"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/network/rm
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker network rm."
relates_to:
---

# docker network rm

> Source: https://docs.docker.com/reference/cli/docker/network/rm · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker network rm.

Description: Remove one or more networks.

Usage: docker network rm NETWORK [NETWORK...]

Aliases: docker network remove. An alias is a short or memorable alternative for a longer command.

## Description

Removes one or more networks by name or identifier. To remove a network, you must first disconnect any containers connected to it.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -f, --force |  | Do not error if the network does not exist |

## Examples

### Remove a network

To remove the network named 'my-network':

```console
$ docker network rm my-network
```

### Remove multiple networks

To delete multiple networks in a single docker network rm command, provide multiple network names or ids:

```console
$ docker network rm 3695c422697f my-network
```

When you specify multiple networks, the command attempts to delete each in turn. If the deletion of one network fails, the command continues to the next on the list. The command reports success or failure for each deletion.
