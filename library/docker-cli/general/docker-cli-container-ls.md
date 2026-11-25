---
title: "docker container ls"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/ls
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container ls."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-ls-2.md
---

# docker container ls

> Source: https://docs.docker.com/reference/cli/docker/container/ls · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container ls.

Description: List containers.

Usage: docker container ls [OPTIONS]

Aliases: docker container list, docker container ps, docker ps. An alias is a short or memorable alternative for a longer command.

## Description

List containers.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -a, --all |  | Show all containers (default shows just running) |
| -f, --filter |  | Filter output based on conditions provided |
| --format |  | Format output using a custom template: 'table' prints output in table format with column headers (default); 'table TEMPLATE' prints output in table format using the given Go template; 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| -n, --last | -1 | Show n last created containers (includes all states) |
| -l, --latest |  | Show the latest created container (includes all states) |
| --no-trunc |  | Don't truncate output |
| -q, --quiet |  | Only display container IDs |
| -s, --size |  | Display total file sizes |

## Do not truncate output (--no-trunc)

```console
$ docker ps --no-trunc
```

docker ps groups exposed ports into a single range if possible. For example, a container that exposes TCP ports 100, 101, 102 displays 100-102/tcp in the PORTS column.

## Show both running and stopped containers (-a, --all)

The docker ps command only shows running containers by default. To see all containers, use the --all (or -a) flag:

```console
$ docker ps -a
```

## Show disk usage by container (--size)

The docker ps --size (or -s) command displays two different on-disk sizes for each container:

```console
$ docker ps --size
```

The "size" information shows the amount of data (on disk) that is used for the writable layer of each container. The "virtual size" is the total amount of disk-space used for the read-only image data used by the container and the writable layer.

## Filtering (--filter)

The --filter (or -f) flag format is a key=value pair. If there is more than one filter, then pass multiple flags (e.g. --filter "foo=bar" --filter "bif=baz").

| Filter | Description |
| --- | --- |
| id | Container's ID |
| name | Container's name |
| label | An arbitrary string representing either a key or a key-value pair. Expressed as <key> or <key>=<value> |
| exited | An integer representing the container's exit code. Only useful with --all. |
| status | One of created, restarting, running, removing, paused, exited, or dead |
| ancestor | Filters containers which share a given image as an ancestor. Expressed as <image-name>[:<tag>], <image id>, or <image@digest> |
| before or since | Filters containers created before or after a given container ID or name |
| volume | Filters running containers which have mounted a given volume or bind mount. |
| network | Filters running containers connected to a given network. |
| publish or expose | Filters containers which publish or expose a given port. Expressed as <port>[/<proto>] or <startport-endport>/[<proto>] |
| health | Filters containers based on their healthcheck status. One of starting, healthy, unhealthy or none. |
| isolation | Windows daemon only. One of default, process, or hyperv. |
| is-task | Filters containers that are a "task" for a service. Boolean option (true or false) |

Label filter: docker ps --filter "label=color" matches containers with the color label regardless of its value. docker ps --filter "label=color=blue" matches containers with the color label with the blue value.

Name filter: docker ps --filter "name=nostalgic_stallman" matches all containers with a name containing that string. Substrings work too, for example --filter "name=nostalgic".
