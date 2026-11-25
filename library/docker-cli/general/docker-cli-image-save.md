---
title: "docker image save"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/save
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image save."
relates_to:
---

# docker image save

> Source: https://docs.docker.com/reference/cli/docker/image/save · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image save.

Description: Save one or more images to a tar archive (streamed to STDOUT by default).

Usage: docker image save [OPTIONS] IMAGE [IMAGE...]

Aliases: docker save. An alias is a short or memorable alternative for a longer command.

## Description

Produces a tarred repository to the standard output stream. Contains all parent layers, and all tags + versions, or specified repo:tag, for each argument provided.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -o, --output |  | Write to a file, instead of STDOUT |
| --platform |  | API 1.48+. Save only the given platform(s). Formatted as a comma-separated list of os[/arch[/variant]] (e.g., linux/amd64,linux/arm64/v8) |

## Examples

### Create a backup that can then be used with docker load

```console
$ docker save busybox > busybox.tar

$ docker save --output busybox.tar busybox

$ docker save -o fedora-all.tar fedora

$ docker save -o fedora-latest.tar fedora:latest
```

### Save an image to a tar.gz file using gzip

```console
$ docker save myimage:latest | gzip > myimage_latest.tar.gz
```

### Cherry-pick particular tags

```console
$ docker save -o ubuntu.tar ubuntu:lucid ubuntu:saucy
```

### Save a specific platform (--platform)

The --platform option specifies which platform variant of the image to save. By default, docker save saves all platform variants present in the daemon's image store. An error is produced if the given platform is not present in the local image store. The platform option takes the os[/arch[/variant]] format; for example linux/amd64 or linux/arm64/v8.

```console
$ docker image save --platform=linux/riscv64 -o alpine-riscv.tar alpine:latest
```

```console
$ docker image save --platform=linux/s390x -o alpine-s390x.tar alpine:latest
Error response from daemon: no suitable export target found for platform linux/s390x
```
