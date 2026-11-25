---
title: "docker container diff"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/diff
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container diff."
relates_to:
---

# docker container diff

> Source: https://docs.docker.com/reference/cli/docker/container/diff · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container diff.

Description: Inspect changes to files or directories on a container's filesystem.

Usage: docker container diff CONTAINER

Aliases: docker diff. An alias is a short or memorable alternative for a longer command.

## Description

List the changed files and directories in a container's filesystem since the container was created. Three different types of change are tracked:

| Symbol | Description |
| --- | --- |
| A | A file or directory was added |
| D | A file or directory was deleted |
| C | A file or directory was changed |

You can use the full or shortened container ID or the container name set using docker run --name option.

## Examples

Inspect the changes to an nginx container:

```console
$ docker diff 1fdfd1f54c1b

C /dev
C /dev/console
C /dev/core
C /dev/stdout
C /dev/fd
C /dev/ptmx
C /dev/stderr
C /dev/stdin
C /run
A /run/nginx.pid
C /var/lib/nginx/tmp
A /var/lib/nginx/tmp/client_body
A /var/lib/nginx/tmp/fastcgi
A /var/lib/nginx/tmp/proxy
A /var/lib/nginx/tmp/scgi
A /var/lib/nginx/tmp/uwsgi
C /var/log/nginx
A /var/log/nginx/access.log
A /var/log/nginx/error.log
```
