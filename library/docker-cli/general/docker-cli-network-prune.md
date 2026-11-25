---
title: "docker network prune"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/network/prune
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker network prune."
relates_to:
---

# docker network prune

> Source: https://docs.docker.com/reference/cli/docker/network/prune · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker network prune.

Description: Remove all unused networks.

Usage: docker network prune [OPTIONS]

## Description

Remove all unused networks. Unused networks are those which are not referenced by any containers.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --filter |  | Provide filter values (e.g. until=<timestamp>) |
| -f, --force |  | Do not prompt for confirmation |

## Examples

```console
$ docker network prune

WARNING! This will remove all custom networks not used by at least one container.
Are you sure you want to continue? [y/N] y
Deleted Networks:
n1
n2
```

### Filtering (--filter)

The filtering flag (--filter) format is of "key=value". If there is more than one filter, pass multiple flags (e.g., --filter "foo=bar" --filter "bif=baz").

When multiple filters are provided, multiple filters with different keys are combined using AND logic, so a network must satisfy all filter conditions to be pruned. Multiple filters with the same key are combined using OR logic.

The currently supported filters are:

- until (<timestamp>): only remove networks created before given timestamp. Accepts Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the daemon machine's time.
- label (label=<key>, label=<key>=<value>, label!=<key>, or label!=<key>=<value>): only remove networks with (or without, in case label!=... is used) the specified labels.

The following removes networks created more than 5 minutes ago. System networks such as bridge, host, and none will never be pruned:

```console
$ docker network prune --force --filter until=5m

Deleted Networks:
foo-1-day-ago
```
