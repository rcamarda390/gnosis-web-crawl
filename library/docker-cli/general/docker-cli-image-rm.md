---
title: "docker image rm"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/rm
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image rm."
relates_to:
---

# docker image rm

> Source: https://docs.docker.com/reference/cli/docker/image/rm · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image rm.

Description: Remove one or more images.

Usage: docker image rm [OPTIONS] IMAGE [IMAGE...]

Aliases: docker image remove, docker rmi. An alias is a short or memorable alternative for a longer command.

## Description

Removes (and un-tags) one or more images from the host node. If an image has multiple tags, using this command with the tag as a parameter only removes the tag. If the tag is the only one for the image, both the image and the tag are removed.

This does not remove images from a registry. You cannot remove an image of a running container unless you use the -f option. To see all images on a host use the docker image ls command.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -f, --force |  | Force removal of the image |
| --no-prune |  | Do not delete untagged parents |
| --platform |  | API 1.50+. Remove only the given platform variant. Formatted as os[/arch[/variant]] (e.g., linux/amd64) |

## Examples

You can remove an image using its short or long ID, its tag, or its digest. If an image has one or more tags referencing it, you must remove all of them before the image is removed. Digest references are removed automatically when an image is removed by tag.

```console
$ docker rmi test1:latest

Untagged: test1:latest

$ docker rmi test:latest

Untagged: test:latest
Deleted: fd484f19954f4920da7ff372b5067f5b7ddb2fd3830cecd17b96ea9e286ba5b8
```

If you use the -f flag and specify the image's short or long ID, then this command untags and removes all images that match the specified ID.

```console
$ docker rmi -f fd484f19954f

Untagged: test1:latest
Untagged: test:latest
Untagged: test2:latest
Deleted: fd484f19954f4920da7ff372b5067f5b7ddb2fd3830cecd17b96ea9e286ba5b8
```

To remove an image using its digest:

```console
$ docker rmi localhost:5000/test/busybox@sha256:cbbf2f9a99b47fc460d422812b6a5adff7dfee951d8fa2e4a98caa0382cfbdbf
```

### Remove specific platforms (--platform)

The --platform option specifies which platform variants of the image to remove. By default, docker image remove removes all platform variants that are present.

Removing a specific platform removes the image from all images that reference the same content, and requires the --force option. Omitting --force produces a warning and the remove is canceled:

```console
$ docker image rm --platform=linux/amd64 alpine
Error response from daemon: Content will be removed from all images referencing this variant. Use —-force to force delete.
```

The platform option takes the os[/arch[/variant]] format. Multiple platforms can be passed by repeating the flag or as a comma-separated list:

```console
$ docker image rm --platform linux/amd64 --platform linux/ppc64le myimage
$ docker image rm --platform linux/amd64,linux/ppc64le myimage
```

```console
$ docker image --platform=linux/amd64,linux/ppc64le --force alpine
```
