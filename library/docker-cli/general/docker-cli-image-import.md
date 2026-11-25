---
title: "docker image import"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/import
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image import."
relates_to:
---

# docker image import

> Source: https://docs.docker.com/reference/cli/docker/image/import · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image import.

Description: Import the contents from a tarball to create a filesystem image.

Usage: docker image import [OPTIONS] file|URL|- [REPOSITORY[:TAG]]

Aliases: docker import. An alias is a short or memorable alternative for a longer command.

## Description

You can specify a URL or - (dash) to take data directly from STDIN. The URL can point to an archive (.tar, .tar.gz, .tgz, .bzip, .tar.xz, or .txz) containing a filesystem or to an individual file on the Docker host. If you specify an archive, Docker untars it in the container relative to the / (root). If you specify an individual file, you must specify the full path within the host. To import from a remote location, specify a URI that begins with the http:// or https:// protocol.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -c, --change |  | Apply Dockerfile instruction to the created image |
| -m, --message |  | Set commit message for imported image |
| --platform |  | API 1.32+. Set platform if server is multi-platform capable |

## Import from a remote location

This creates a new untagged image.

```console
$ docker import https://example.com/exampleimage.tgz
```

## Import from a local file

Import to docker via pipe and STDIN:

```console
$ cat exampleimage.tgz | docker import - exampleimagelocal:new
```

Import to docker from a local archive:

```console
$ docker import /path/to/exampleimage.tgz
```

## Import from a local directory

```console
$ sudo tar -c . | docker import - exampleimagedir
```

Note the sudo in this example. You must preserve the ownership of the files (especially root ownership) during the archiving with tar. If you are not root (or the sudo command) when you tar, then the ownerships might not get preserved.

## Import with new configurations (-c, --change)

The --change option applies Dockerfile instructions to the image that is created. Only metadata (configuration) instructions are supported: CMD, ENTRYPOINT, ENV, EXPOSE, HEALTHCHECK, LABEL, ONBUILD, STOPSIGNAL, USER, VOLUME, and WORKDIR.

```console
$ docker import --change "ENV DEBUG=true" ./rootfs.tgz exampleimagedir
```

The --change option can be set multiple times:

```console
$ docker import \
    --change "ENV DEBUG=true" \
    --change "LABEL LABEL1=hello" \
    --change "LABEL LABEL2=world" \
    ./rootfs.tgz exampleimagedir
```

## Import with a commit message (-m, --message)

The --message (or -m) option sets a custom comment in the image's metadata, shown in the Comment column of docker image history.

```console
$ docker import --message "New image imported from tarball" ./rootfs.tgz exampleimagelocal:new
```

## When the daemon supports multiple operating systems

If the daemon supports multiple operating systems, and the image being imported does not match the default operating system, add --platform. This is necessary when importing a Linux image into a Windows daemon:

```console
$ docker import --platform=linux .\linuximage.tar
```

## Set the platform for the imported image (--platform)

The --platform option sets the platform for the imported image, overriding the daemon's native platform. The platform option takes the os[/arch[/variant]] format, for example linux/amd64 or linux/arm64/v8.

```console
$ docker image import --platform=linux/amd64  ./rootfs.tgz imported:latest
```

After importing, the platform is set in the image configuration:

```console
$ docker image inspect --format '{{.Os}}/{{.Architecture}}' imported:latest
linux/amd64
```
