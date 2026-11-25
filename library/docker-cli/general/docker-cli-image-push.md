---
title: "docker image push"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/push
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image push."
relates_to:
---

# docker image push

> Source: https://docs.docker.com/reference/cli/docker/image/push · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image push.

Description: Upload an image to a registry.

Usage: docker image push [OPTIONS] NAME[:TAG]

Aliases: docker push. An alias is a short or memorable alternative for a longer command.

## Description

Use docker image push to share your images to the Docker Hub registry or to a self-hosted one.

Refer to the docker image tag reference for more information about valid image and tag names.

Killing the docker image push process, for example by pressing CTRL-c while it is running in a terminal, terminates the push operation.

Progress bars are shown during docker push, which show the uncompressed size. The actual amount of data that's pushed will be compressed before sending, so the uploaded size will not be reflected by the progress bar.

Registry credentials are managed by docker login.

### Concurrent uploads

By default the Docker daemon will push five layers of an image at a time. If you are on a low bandwidth connection this may cause timeout issues and you may want to lower this via the --max-concurrent-uploads daemon option.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -a, --all-tags |  | Push all tags of an image to the repository |
| --platform |  | API 1.46+. Push a platform-specific manifest as a single-platform image to the registry. Image index won't be pushed, meaning that other manifests, including attestations won't be preserved. Explicit platform format: os[/arch[/variant]] (e.g. linux/amd64) |
| -q, --quiet |  | Suppress verbose output |

## Examples

### Push a new image to a registry

First save the new image by finding the container ID (using docker container ls) and then committing it to a new image name. Only a-z0-9-_. are allowed when naming images:

```console
$ docker container commit c16378f943fe rhel-httpd:latest
```

Now, push the image to the registry. In this example the registry is on host named registry-host and listening on port 5000. Tag the image with the host name or IP address, and the port of the registry:

```console
$ docker image tag rhel-httpd:latest registry-host:5000/myadmin/rhel-httpd:latest

$ docker image push registry-host:5000/myadmin/rhel-httpd:latest
```

Check that this worked by running docker image ls. You should see both rhel-httpd and registry-host:5000/myadmin/rhel-httpd listed.

### Push all tags of an image (-a, --all-tags)

Use the -a (or --all-tags) option to push all tags of a local image.

```console
$ docker image tag myimage registry-host:5000/myname/myimage:latest
$ docker image tag myimage registry-host:5000/myname/myimage:v1.0.1
$ docker image tag myimage registry-host:5000/myname/myimage:v1.0
$ docker image tag myimage registry-host:5000/myname/myimage:v1

$ docker image push --all-tags registry-host:5000/myname/myimage
```
