---
title: "docker image ls"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/ls
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image ls."
relates_to:
  - by-subject/docker-cli/general/docker-cli-image-ls-2.md
---

# docker image ls

> Source: https://docs.docker.com/reference/cli/docker/image/ls · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image ls.

Description: List images.

Usage: docker image ls [OPTIONS] [REPOSITORY[:TAG]]

Aliases: docker image list, docker images. An alias is a short or memorable alternative for a longer command.

## Description

The default docker images will show all top level images, their repository and tags, and their size.

Docker images have intermediate layers that increase reusability, decrease disk usage, and speed up docker build by allowing each step to be cached. These intermediate layers are not shown by default.

Untagged (dangling) images are also hidden by default. Use the -a (--all) flag to show intermediate layers and dangling images.

The SIZE is the cumulative space taken up by the image and all its parent images. This is also the disk space used by the contents of the Tar file created when you docker save an image.

An image will be listed more than once if it has multiple repository names or tags. This single image (identifiable by its matching IMAGE ID) uses up the SIZE listed only once.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -a, --all |  | Show all images (default hides intermediate and dangling images) |
| --digests |  | Show digests |
| -f, --filter |  | Filter output based on conditions provided |
| --format |  | Format output using a custom template: 'table' prints output in table format with column headers (default); 'table TEMPLATE' prints output in table format using the given Go template; 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| --no-trunc |  | Don't truncate output |
| -q, --quiet |  | Only show image IDs |
| --tree |  | API 1.47+. Experimental (CLI). List multi-platform images as a tree |

## List the most recently created images

```console
$ docker images

REPOSITORY                TAG                 IMAGE ID            CREATED             SIZE
<none>                    <none>              77af4d6b9913        19 hours ago        1.089 GB
committ                   latest              b6fa739cedf5        19 hours ago        1.089 GB
docker                    latest              30557a29d5ab        20 hours ago        1.089 GB
postgres                  9                   746b819f315e        4 days ago          213.4 MB
postgres                  latest              746b819f315e        4 days ago          213.4 MB
```

## List images by name and tag

The docker images command takes an optional [REPOSITORY[:TAG]] argument that restricts the list to images that match the argument. If you specify REPOSITORY but no TAG, the command lists all images in the given repository. The [REPOSITORY[:TAG]] value must be an exact match: docker images jav does not match the image java.

```console
$ docker images java

REPOSITORY          TAG                 IMAGE ID            CREATED             SIZE
java                8                   308e519aac60        6 days ago          824.5 MB
java                7                   493d82594c15        3 months ago        656.3 MB
java                latest              2711b1d6f3aa        5 months ago        603.9 MB
```

```console
$ docker images java:8
```

If nothing matches REPOSITORY[:TAG], the list is empty.

## List the full length image IDs (--no-trunc)

```console
$ docker images --no-trunc
```

## List image digests (--digests)

Images that use the v2 or later format have a content-addressable identifier called a digest. As long as the input used to generate the image is unchanged, the digest value is predictable.

```console
$ docker images --digests
```

When pushing or pulling to a 2.0 registry, the push or pull command output includes the image digest. You can pull using a digest value. You can also reference by digest in create, run, and rmi commands, as well as the FROM image reference in a Dockerfile.
