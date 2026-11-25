---
title: "docker container ls: Filtering (--filter) (cont. 1)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/ls
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container ls: Filtering (--filter) (cont. 1)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-ls.md
---

# docker container ls

> Source: https://docs.docker.com/reference/cli/docker/container/ls · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container ls: Filtering (--filter) (cont. 1).

## Filtering (--filter) (cont. 1)

Exited filter: docker ps -a --filter 'exited=0' matches containers that exited successfully. docker ps -a --filter 'exited=137' matches containers that were killed with SIGKILL(9). Any of these events result in a 137 status: the init process of the container is killed manually, docker kill kills the container, or the Docker daemon restarts which kills all running containers.

Status filter: docker ps --filter status=running and docker ps --filter status=paused list containers by status. The possible values are:

| Status | Description |
| --- | --- |
| created | A container that has never been started. |
| running | A running container, started by either docker start or docker run. |
| paused | A paused container. See docker pause. |
| restarting | A container which is starting due to the designated restart policy for that container. |
| exited | A container which is no longer running. |
| removing | A container which is in the process of being removed. See docker rm. |
| dead | A "defunct" container, only partially removed. dead containers cannot be (re)started, only removed. |

Ancestor filter: docker ps --filter ancestor=ubuntu matches containers using the latest ubuntu image. Use ancestor=ubuntu:24.04 to match a specific tag. The filter also accepts image:tag@digest, a short ID, or a full ID. If you don't specify a tag, the latest tag is used.

Create time filters: docker ps -f before=<container> shows only containers created before the container with the given ID or name. docker ps -f since=<container> shows only containers created since that container.

Volume filter: docker ps --filter volume=remote-volume or docker ps --filter volume=/data shows containers that mount a specific volume or have a volume mounted at a path.

Network filter: docker ps --filter network=net1 shows containers connected to a network with the given name or ID.

## Filtering (--filter) (cont. 2)

Publish and expose filters: docker ps -a --filter publish=80 matches containers with published port 80. docker ps --filter expose=8000-8080/tcp matches containers with exposed TCP ports in the range 8000-8080. The default protocol is tcp when not specified.

## Format the output (--format)

The formatting option (--format) pretty-prints container output using a Go template.

| Placeholder | Description |
| --- | --- |
| .ID | Container ID |
| .Image | Image ID |
| .Command | Quoted command |
| .CreatedAt | Time when the container was created. |
| .RunningFor | Elapsed time since the container was started. |
| .Ports | Exposed ports. |
| .State | Container status (for example; "created", "running", "exited"). |
| .Status | Container status with details about duration and health-status. |
| .HealthStatus | Container health status ("starting", "healthy", "unhealthy"; empty when unavailable). |
| .Size | Container disk size. |
| .Names | Container names. |
| .Labels | All labels assigned to the container. |
| .Label | Value of a specific label for this container. For example {{.Label "com.docker.swarm.cpu"}} |
| .Mounts | Names of the volumes mounted in this container. |
| .Networks | Names of the networks attached to this container. |

When using the --format option, the ps command will either output the data exactly as the template declares or, when using the table directive, includes column headers as well.

```console
$ docker ps --format "{{.ID}}: {{.Command}}"

a87ecb4f327c: /bin/sh -c #(nop) MA
01946d9d34d8: /bin/sh -c #(nop) MA
c1d3b0166030: /bin/sh -c yum -y up
41d50ecd2f57: /bin/sh -c #(nop) MA
```

```console
$ docker ps --format "table {{.ID}}\t{{.Labels}}"
```

To list all running containers in JSON format, use the json directive:

```console
$ docker ps --format json
```
