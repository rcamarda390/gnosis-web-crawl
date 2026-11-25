---
title: "docker image history"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/history
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image history."
relates_to:
---

# docker image history

> Source: https://docs.docker.com/reference/cli/docker/image/history · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image history.

Description: Show the history of an image.

Usage: docker image history [OPTIONS] IMAGE

Aliases: docker history. An alias is a short or memorable alternative for a longer command.

## Description

Show the history of an image. By default, docker history shows the history for the daemon's native platform or if not present, the first available platform.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --format |  | Format output using a custom template: 'table' prints output in table format with column headers (default); 'table TEMPLATE' prints output in table format using the given Go template; 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| -H, --human | true | Print sizes and dates in human readable format |
| --no-trunc |  | Don't truncate output |
| --platform |  | API 1.48+. Show history for the given platform. Formatted as os[/arch[/variant]] (e.g., linux/amd64) |
| -q, --quiet |  | Only show image IDs |

## Examples

To see how the docker:latest image was built:

```console
$ docker history docker

IMAGE               CREATED             CREATED BY                                      SIZE                COMMENT
3e23a5875458        8 days ago          /bin/sh -c #(nop) ENV LC_ALL=C.UTF-8            0 B
8578938dd170        8 days ago          /bin/sh -c dpkg-reconfigure locales &&    loc   1.245 MB
be51b77efb42        8 days ago          /bin/sh -c apt-get update && apt-get install    338.3 MB
4b137612be55        6 weeks ago         /bin/sh -c #(nop) ADD jessie.tar.xz in /        121 MB
750d58736b4b        6 weeks ago         /bin/sh -c #(nop) MAINTAINER Tianon Gravi <ad   0 B
511136ea3c5a        9 months ago                                                        0 B                 Imported from -
```

To see how the docker:scm image was added to a container's base image:

```console
$ docker history docker:scm
```

## Format the output (--format)

The formatting option (--format) pretty-prints history output using a Go template.

| Placeholder | Description |
| --- | --- |
| .ID | Image ID |
| .CreatedSince | Elapsed time since the image was created if --human=true, otherwise timestamp of when image was created |
| .CreatedAt | Timestamp of when image was created |
| .CreatedBy | Command that was used to create the image |
| .Size | Image disk size |
| .Comment | Comment for image |

When using the --format option, the history command either outputs the data exactly as the template declares or, when using the table directive, includes column headers as well.

```console
$ docker history --format "{{.ID}}: {{.CreatedSince}}" busybox

f6e427c148a7: 4 weeks ago
<missing>: 4 weeks ago
```

## Show history for a specific platform (--platform)

The --platform option selects which platform variant to show history for if multiple platforms are present. The platform option takes the os[/arch[/variant]] format, for example linux/amd64 or linux/arm64/v8. Architecture and variant are optional, and if omitted falls back to the daemon's defaults. An error is produced if the given platform is not present in the local image cache.

```console
$ docker image history --platform=linux/riscv64 alpine
```
