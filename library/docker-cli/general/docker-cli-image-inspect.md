---
title: "docker image inspect"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/inspect
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image inspect."
relates_to:
---

# docker image inspect

> Source: https://docs.docker.com/reference/cli/docker/image/inspect · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image inspect.

Description: Display detailed information on one or more images.

Usage: docker image inspect [OPTIONS] IMAGE [IMAGE...]

## Description

Display detailed information on one or more images.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -f, --format |  | Format output using a custom template: 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| --platform |  | API 1.49+. Inspect a specific platform of the multi-platform image. If the image or the server is not multi-platform capable, the command will error out if the platform does not match. Explicit platform format: os[/arch[/variant]] (e.g. linux/amd64) |

## Examples

```console
$ docker image inspect --format '{{.Os}}/{{.Architecture}}' imported:latest
linux/amd64
```
