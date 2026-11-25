---
title: "docker container create: Options (cont. 3)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/create
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container create: Options (cont. 3)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-create.md
  - by-subject/docker-cli/general/docker-cli-container-create-2.md
---

# docker container create

> Source: https://docs.docker.com/reference/cli/docker/container/create · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container create: Options (cont. 3).

## Options (cont. 3)

| Option | Default | Description |
| --- | --- | --- |
| --storage-opt |  | Storage driver options for the container |
| --sysctl |  | Sysctl options |
| --tmpfs |  | Mount a tmpfs directory |
| -t, --tty |  | Allocate a pseudo-TTY |
| --ulimit |  | Ulimit options |
| --umask |  | API 1.56+. Set umask for the container |
| --use-api-socket |  | Experimental (CLI). Bind mount Docker API socket and required auth |
| -u, --user |  | Username or UID (format: name\|uid[:group\|gid]) |
| --userns |  | User namespace to use |
| --uts |  | UTS namespace to use |
| -v, --volume |  | Bind mount a volume |
| --volume-driver |  | Optional volume driver for the container |
| --volumes-from |  | Mount volumes from the specified container(s) |
| -w, --workdir |  | Working directory inside the container |

## Examples

### Create and start a container

The following example creates an interactive container with a pseudo-TTY attached, then starts the container and attaches to it:

```console
$ docker container create -i -t --name mycontainer alpine
6d8af538ec541dd581ebc2a24153a28329acb5268abe5ef868c1f1a261221752

$ docker container start --attach -i mycontainer
/ # echo hello world
hello world
```

The above is the equivalent of a docker run:

```console
$ docker run -it --name mycontainer2 alpine
/ # echo hello world
hello world
```

### Initialize volumes

Container volumes are initialized during the docker create phase (i.e., docker run too). For example, this allows you to create the data volume container, and then use it from another container:

```console
$ docker create -v /data --name data ubuntu

240633dfbb98128fa77473d3d9018f6123b99c454b3251427ae190a7d951ad57

$ docker run --rm --volumes-from data ubuntu ls -la /data
```

Similarly, create a host directory bind mounted volume container, which can then be used from the subsequent container:

```console
$ docker create -v /home/docker:/docker --name docker ubuntu

9aa88c08f319cd1e4515c3c46b0de7cc9aa75e878357b1e96f91e2c773029f03

$ docker run --rm --volumes-from docker ubuntu ls -la /docker
```
