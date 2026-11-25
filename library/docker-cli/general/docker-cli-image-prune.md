---
title: "docker image prune"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/prune
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image prune."
relates_to:
---

# docker image prune

> Source: https://docs.docker.com/reference/cli/docker/image/prune · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image prune.

Description: Remove unused images.

Usage: docker image prune [OPTIONS]

## Description

Remove all dangling images. If -a is specified, also remove all images not referenced by any container.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -a, --all |  | Remove all unused images, not just dangling ones |
| --filter |  | Provide filter values (e.g. until=<timestamp>) |
| -f, --force |  | Do not prompt for confirmation |

## Examples

Remove all images without at least one container associated to them:

```console
$ docker image prune -a

WARNING! This will remove all images without at least one container associated to them.
Are you sure you want to continue? [y/N] y
Deleted Images:
untagged: alpine:latest
deleted: sha256:4e38e38c8ce0b8d9041a9c4fefe786631d1416225e13b0bfe8cfa2321aec4bba

Total reclaimed space: 16.43 MB
```

## Filtering (--filter)

The filtering flag (--filter) format is of "key=value". If there is more than one filter, pass multiple flags (e.g., --filter "foo=bar" --filter "bif=baz").

When multiple filters are provided, multiple filters with different keys are combined using AND logic, so an image must satisfy all filter conditions to be pruned. Multiple filters with the same key are combined using OR logic, so an image is pruned if it matches any of the values for that key.

The currently supported filters are:

- until (<timestamp>): only remove images created before given timestamp. Accepts Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the daemon machine's time.
- label (label=<key>, label=<key>=<value>, label!=<key>, or label!=<key>=<value>): only remove images with (or without, in case label!=... is used) the specified labels.

Remove images created before a given date:

```console
$ docker image prune -a --force --filter "until=2017-01-04T00:00:00"
```

Remove images created more than 10 days (240h) ago:

```console
$ docker image prune -a --force --filter "until=240h"
```

Remove images with the label deprecated:

```console
$ docker image prune --filter="label=deprecated"
```

Remove images with the label maintainer set to john:

```console
$ docker image prune --filter="label=maintainer=john"
```

Remove images which have no maintainer label:

```console
$ docker image prune --filter="label!=maintainer"
```

Note: You are prompted for confirmation before prune removes anything, but you are not shown a list of what will potentially be removed. With positive label filters, docker image ls with the same filter syntax previews the matches. Negative label filters can't be previewed that way.
