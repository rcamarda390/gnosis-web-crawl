---
title: "docker image pull"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/pull
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image pull."
relates_to:
---

# docker image pull

> Source: https://docs.docker.com/reference/cli/docker/image/pull · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image pull.

Description: Download an image from a registry.

Usage: docker image pull [OPTIONS] NAME[:TAG|@DIGEST]

Aliases: docker pull. An alias is a short or memorable alternative for a longer command.

## Description

Most of your images will be created on top of a base image from the Docker Hub registry. Docker Hub contains many pre-built images that you can pull and try without needing to define and configure your own.

To download a particular image, or set of images (i.e., a repository), use docker pull.

### Proxy configuration

If you are behind an HTTP proxy server, for example in corporate settings, you may have to configure the Docker daemon to use the proxy server for operations such as pulling and pushing images. Refer to the dockerd command-line reference for details.

### Concurrent downloads

By default the Docker daemon downloads three layers of an image at a time. If you are on a low bandwidth connection this may cause timeout issues and you may want to lower this via the --max-concurrent-downloads daemon option.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -a, --all-tags |  | Download all tagged images in the repository |
| --platform |  | API 1.32+. Set platform if server is multi-platform capable |
| -q, --quiet |  | Suppress verbose output |

## Pull an image from Docker Hub

If no tag is provided, Docker Engine uses the :latest tag as a default. This example pulls the debian:latest image:

```console
$ docker image pull debian

Using default tag: latest
latest: Pulling from library/debian
e756f3fdd6a3: Pull complete
Digest: sha256:3f1d6c17773a45c97bd8f158d665c9709d7b29ed7917ac934086ad96f92e4510
Status: Downloaded newer image for debian:latest
docker.io/library/debian:latest
```

Layers can be reused by images. For example, the debian:bookworm image shares its layer with the debian:latest. Pulling debian:bookworm only pulls its metadata, not its layers, because the layer is already present locally:

```console
$ docker image pull debian:bookworm
```

Docker uses a content-addressable image store. Images tagged with different names but the same image ID are the same image, and their layers are stored only once.

## Pull an image by digest (immutable identifier)

Pulling by digest pins an image to a specific version, so the image you use is always the same. Docker prints the digest after a pull:

```console
$ docker pull ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
```

A digest can also be used in the FROM of a Dockerfile:

```dockerfile
FROM ubuntu@sha256:2e863c44b718727c860746568e1d54afd13b2fa71b160f5cd9058fc436217b30
```

Note: Using a digest "pins" an image to a specific version in time. Docker does therefore not pull updated versions of an image, which may include security updates. To pull an updated image, you need to change the digest accordingly.

## Pull from a different registry

A registry path is similar to a URL, but does not contain a protocol specifier. The following command pulls the testing/test-image image from a local registry listening on port 5000:

```console
$ docker image pull myregistry.local:5000/testing/test-image
```

Registry credentials are managed by docker login. Docker uses the https:// protocol to communicate with a registry, unless the registry is allowed to be accessed over an insecure connection.

## Pull a repository with multiple images (-a, --all-tags)

To pull all images from a repository, provide the -a (or --all-tags) option:

```console
$ docker image pull --all-tags ubuntu
```

## Cancel a pull

Killing the docker pull process, for example by pressing CTRL-c while it is running in a terminal, will terminate the pull operation. The Engine also terminates a pull operation when the connection between the daemon and the client is cut or lost.
