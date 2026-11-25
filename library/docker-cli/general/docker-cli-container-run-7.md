---
title: "docker container run: Publish or expose port (-p, --expose)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Publish or expose port (-p, --expose)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-6.md
  - by-subject/docker-cli/general/docker-cli-container-run-8.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Publish or expose port (-p, --expose).

## Publish or expose port (-p, --expose)

```console
$ docker run -p 127.0.0.1:80:8080/tcp nginx:alpine
```

This binds port 8080 of the container to TCP port 80 on 127.0.0.1 of the
host. You can also specify udp and sctp ports. The
[Networking overview\
page](https://docs.docker.com/network/) explains in detail how to publish ports
with Docker.

> Note
>
> If you don't specify an IP address (i.e., -p 80:80 instead of -p 127.0.0.1:80:80) when publishing a container's ports, Docker publishes the
> port on all interfaces (address 0.0.0.0) by default. These ports are
> externally accessible. This also applies if you configured UFW to block this
> specific port, as Docker manages its own iptables rules.
> [Read\
> more](https://docs.docker.com/network/packet-filtering-firewalls/)

```console
$ docker run --expose 80 nginx:alpine
```

This exposes port 80 of the container without publishing the port to the host
system's interfaces.

## Publish all exposed ports (-P, --publish-all)

```console
$ docker run -P nginx:alpine
```

The -P, or --publish-all, flag publishes all the exposed ports to the host.
Docker binds each exposed port to a random port on the host.

The -P flag only publishes port numbers that are explicitly flagged as
exposed, either using the Dockerfile EXPOSE instruction or the --expose
flag for the docker run command.

The range of ports are within an _ephemeral port range_ defined by
/proc/sys/net/ipv4/ip_local_port_range. Use the -p flag to explicitly map a
single port or range of ports.

## Set the pull policy (--pull)

Use the --pull flag to set the image pull policy when creating (and running)
the container.

The --pull flag can take one of these values:

| Value | Description |
| --- | --- |
| missing (default) | Pull the image if it was not found in the image cache, or use the cached image otherwise. |
| never | Do not pull the image, even if it's missing, and produce an error if the image does not exist in the image cache. |
| always | Always perform a pull before creating the container. |

When creating (and running) a container from an image, the daemon checks if the
image exists in the local image cache. If the image is missing, an error is
returned to the CLI, allowing it to initiate a pull.

The default (missing) is to only pull the image if it's not present in the
daemon's image cache. This default allows you to run images that only exist
locally (for example, images you built from a Dockerfile, but that have not
been pushed to a registry), and reduces networking.

The always option always initiates a pull before creating the container. This
option makes sure the image is up-to-date, and prevents you from using outdated
images, but may not be suitable in situations where you want to test a locally
built image before pushing (as pulling the image overwrites the existing image
in the image cache).

The never option disables (implicit) pulling images when creating containers,
and only uses images that are available in the image cache. If the specified
image is not found, an error is produced, and the container is not created.
This option is useful in situations where networking is not available, or to
prevent images from being pulled implicitly when creating containers.

The following example shows docker run with the --pull=never option set,
which produces en error as the image is missing in the image-cache:

```console
$ docker run --pull=never hello-world
docker: Error response from daemon: No such image: hello-world:latest.
```
