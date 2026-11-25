---
title: "docker image load"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/load
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image load."
relates_to:
---

# docker image load

> Source: https://docs.docker.com/reference/cli/docker/image/load · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image load.

Description: Load an image from a tar archive or STDIN.

Usage: docker image load [OPTIONS]

Aliases: docker load. An alias is a short or memorable alternative for a longer command.

## Description

Load an image or repository from a tar archive (even if compressed with gzip, bzip2, xz or zstd) from a file or STDIN. It restores both images and tags.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -i, --input |  | Read from tar archive file, instead of STDIN |
| --platform |  | API 1.48+. Load only the given platform(s). Formatted as a comma-separated list of os[/arch[/variant]] (e.g., linux/amd64,linux/arm64/v8). |
| -q, --quiet |  | Suppress the load output |

## Examples

### Load images from STDIN

```console
$ docker load < busybox.tar.gz

Loaded image: busybox:latest
$ docker images
REPOSITORY          TAG                 IMAGE ID            CREATED             SIZE
busybox             latest              769b9341d937        7 weeks ago         2.489 MB
```

### Load images from a file (--input)

```console
$ docker load --input fedora.tar

Loaded image: fedora:rawhide
Loaded image: fedora:20
```

### Load a specific platform (--platform)

The --platform option loads only the given platform variant of the image. By default, docker load loads all platform variants present in the archive. An error is produced if the given platform is not present in the archive. The platform option takes the os[/arch[/variant]] format; for example linux/amd64 or linux/arm64/v8.

```console
$ docker image load -i image.tar --platform=linux/amd64
Loaded image: alpine:latest
```

```console
$ docker image load -i image.tar --platform=linux/ppc64le
requested platform (linux/ppc64le) not found: image might be filtered out
```
