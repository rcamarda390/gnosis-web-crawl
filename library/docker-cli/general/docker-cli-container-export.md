---
title: "docker container export"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/export
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container export."
relates_to:
---

# docker container export

> Source: https://docs.docker.com/reference/cli/docker/container/export · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container export.

Description: Export a container's filesystem as a tar archive.

Usage: docker container export [OPTIONS] CONTAINER

Aliases: docker export. An alias is a short or memorable alternative for a longer command.

## Description

The docker export command doesn't export the contents of volumes associated with the container. If a volume is mounted on top of an existing directory in the container, docker export exports the contents of the underlying directory, not the contents of the volume.

Refer to "Backup, restore, or migrate data volumes" in the user guide for examples on exporting data in a volume.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -o, --output |  | Write to a file, instead of STDOUT |

## Examples

The following commands produce the same result.

```console
$ docker export red_panda > latest.tar
```

```console
$ docker export --output="latest.tar" red_panda
```
