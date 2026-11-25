---
title: "docker volume rm"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/volume/rm
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker volume rm."
relates_to:
---

# docker volume rm

> Source: https://docs.docker.com/reference/cli/docker/volume/rm · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker volume rm.

Description: Remove one or more volumes.

Usage: docker volume rm [OPTIONS] VOLUME [VOLUME...]

Aliases: docker volume remove. An alias is a short or memorable alternative for a longer command.

## Description

Remove one or more volumes. You can't remove a volume that's in use by a container.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -f, --force |  | API 1.25+. Force the removal of one or more volumes |

## Examples

```console
$ docker volume rm hello

hello
```
