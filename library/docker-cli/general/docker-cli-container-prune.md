---
title: "docker container prune"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/prune
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container prune."
relates_to:
---

# docker container prune

> Source: https://docs.docker.com/reference/cli/docker/container/prune · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container prune.

Description: Remove all stopped containers.

Usage: docker container prune [OPTIONS]

## Description

Removes all stopped containers.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --filter |  | Provide filter values (e.g. until=<timestamp>) |
| -f, --force |  | Do not prompt for confirmation |

## Examples

### Prune containers

```console
$ docker container prune
WARNING! This will remove all stopped containers.
Are you sure you want to continue? [y/N] y
Deleted Containers:
4a7f7eebae0f63178aff7eb0aa39cd3f0627a203ab2df258c1a00b456cf20063
f98f9c2aa1eaf727e4ec9c0283bc7d4aa4762fbdba7f26191f26c97f64090360

Total reclaimed space: 212 B
```

### Filtering (--filter)

The filtering flag (--filter) format is of "key=value". If there is more than one filter, then pass multiple flags (e.g., --filter "foo=bar" --filter "bif=baz").

When multiple filters are provided, they are combined as follows. Multiple filters with different keys are combined using AND logic, so a container must satisfy all filter conditions to be pruned. Multiple filters with the same key are combined using OR logic, so a container is pruned if it matches any of the values for that key.

The currently supported filters are:

- until (<timestamp>): only remove containers created before given timestamp. Accepts Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the daemon machine's time.
- label (label=<key>, label=<key>=<value>, label!=<key>, or label!=<key>=<value>): only remove containers with (or without, in case label!=... is used) the specified labels.

For example, --filter "label=foo" --filter "until=24h" prunes containers that have the foo label and were created more than 24 hours ago. Conversely, --filter "label=foo" --filter "label=bar" prunes containers that have either the foo or bar label.

```console
$ docker container prune --force --filter "until=5m"
```

```console
$ docker container prune --force --filter "until=2017-01-04T13:10:00"
```
