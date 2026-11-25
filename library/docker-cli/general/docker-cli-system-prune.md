---
title: "docker system prune"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/system/prune
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker system prune."
relates_to:
---

# docker system prune

> Source: https://docs.docker.com/reference/cli/docker/system/prune · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker system prune.

Description: Remove unused data.

Usage: docker system prune [OPTIONS]

## Description

Remove all unused containers, networks, images (both dangling and unused), unused build cache, and optionally, volumes.

Build cache is always eligible for pruning with this command (including BuildKit cache mounts created with RUN --mount=type=cache). Use docker builder prune if you only want to reclaim build cache without removing containers, networks, or images.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -a, --all |  | Remove all unused images not just dangling ones |
| --filter |  | API 1.28+. Provide filter values (e.g. label=<key>=<value>) |
| -f, --force |  | Do not prompt for confirmation |
| --volumes |  | Prune anonymous volumes |

## Examples

```console
$ docker system prune

WARNING! This will remove:
        - all stopped containers
        - all networks not used by at least one container
        - all dangling images
        - unused build cache
Are you sure you want to continue? [y/N] y

Deleted Containers:
f44f9b81948b3919590d5f79a680d8378f1139b41952e219830a33027c80c867
792776e68ac9d75bce4092bc1b5cc17b779bc926ab04f4185aec9bf1c0d4641f

Deleted Networks:
network1
network2

Total reclaimed space: 1.84kB
```

By default, volumes aren't removed to prevent important data from being deleted if there is currently no container using the volume. Use the --volumes flag to prune anonymous volumes as well:

```console
$ docker system prune -a --volumes
```

### Filtering (--filter)

The filtering flag (--filter) format is of "key=value". If there is more than one filter, pass multiple flags (e.g., --filter "foo=bar" --filter "bif=baz").

When multiple filters are provided, multiple filters with different keys are combined using AND logic, so an item must satisfy all filter conditions to be pruned. Multiple filters with the same key are combined using OR logic.

The currently supported filters are:

- until (<timestamp>): only remove containers, images, and networks created before given timestamp. Accepts Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the daemon machine's time.
- label (label=<key>, label=<key>=<value>, label!=<key>, or label!=<key>=<value>): only remove containers, images, networks, and volumes with (or without, in case label!=... is used) the specified labels.

For example, --filter "label=foo" --filter "until=24h" prunes items that have the foo label and were created more than 24 hours ago.
