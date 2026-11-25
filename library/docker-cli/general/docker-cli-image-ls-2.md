---
title: "docker image ls: Filtering (--filter)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/ls
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image ls: Filtering (--filter)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-image-ls.md
---

# docker image ls

> Source: https://docs.docker.com/reference/cli/docker/image/ls · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image ls: Filtering (--filter).

## Filtering (--filter)

The filtering flag (-f or --filter) format is of "key=value". If there is more than one filter, pass multiple flags (e.g., --filter "foo=bar" --filter "bif=baz"). The currently supported filters are:

- dangling (boolean, true or false)
- label (label=<key> or label=<key>=<value>)
- before (<image-name>[:<tag>], <image id> or <image@digest>): filter images created before given id or references
- since (<image-name>[:<tag>], <image id> or <image@digest>): filter images created since given id or references
- reference (pattern of an image reference): filter images whose reference matches the specified pattern

Show untagged images (dangling):

```console
$ docker images --filter "dangling=true"
```

This displays untagged images that are the leaves of the images tree (not intermediary layers). These images occur when a new build of an image takes the repo:tag away from the image ID, leaving it as <none>:<none> or untagged. You can use this with docker rmi for batch cleanup:

```console
$ docker rmi $(docker images -f "dangling=true" -q)
```

Show images with a given label:

```console
$ docker images --filter "label=com.example.version"
$ docker images --filter "label=com.example.version=1.0"
```

Filter images by time:

```console
$ docker images --filter "before=image1"
$ docker images --filter "since=image3"
```

Filter images by reference:

```console
$ docker images --filter=reference='busy*:*libc'
```

Filtering with multiple reference filters matches either pattern:

```console
$ docker images --filter=reference='busy*:uclibc' --filter=reference='busy*:glibc'
```

## Format the output (--format)

The formatting option (--format) pretty prints image output using a Go template.

| Placeholder | Description |
| --- | --- |
| .ID | Image ID |
| .Repository | Image repository |
| .Tag | Image tag |
| .Digest | Image digest |
| .CreatedSince | Elapsed time since the image was created |
| .CreatedAt | Time when the image was created |
| .Size | Image disk size |

When using the --format option, the image command will either output the data exactly as the template declares or, when using the table directive, will include column headers as well.

```console
$ docker images --format "{{.ID}}: {{.Repository}}"
```

```console
$ docker images --format "table {{.ID}}\t{{.Repository}}\t{{.Tag}}"
```

To list all images in JSON format, use the json directive:

```console
$ docker images --format json
```
