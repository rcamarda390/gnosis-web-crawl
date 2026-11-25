---
title: "docker container stats"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/stats
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container stats."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-stats-2.md
---

# docker container stats

> Source: https://docs.docker.com/reference/cli/docker/container/stats · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container stats.

Description: Display a live stream of container(s) resource usage statistics.

Usage: docker container stats [OPTIONS] [CONTAINER...]

Aliases: docker stats. An alias is a short or memorable alternative for a longer command.

## Description

The docker stats command returns a live data stream for running containers. To limit data to one or more specific containers, specify a list of container names or ids separated by a space. You can specify a stopped container but stopped containers do not return any data.

If you need more detailed information about a container's resource usage, use the /containers/(id)/stats API endpoint.

Note: On Linux, the Docker CLI reports memory usage by subtracting cache usage from the total memory usage. The API does not perform such a calculation but rather provides the total memory usage and the amount from the cache so that clients can use the data as needed. The cache usage is defined as the value of total_inactive_file field in the memory.stat file on cgroup v1 hosts. On Docker 19.03 and older, the cache usage was defined as the value of cache field. On cgroup v2 hosts, the cache usage is defined as the value of inactive_file field.

Note: The PIDS column contains the number of processes and kernel threads created by that container. A large number in the PIDS column combined with a small number of processes (as reported by ps or top) may indicate that something in the container is creating many threads.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -a, --all |  | Show all containers (default shows just running) |
| --format |  | Format output using a custom template: 'table' prints output in table format with column headers (default); 'table TEMPLATE' prints output in table format using the given Go template; 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| --no-stream |  | Disable streaming stats and only pull the first result |
| --no-trunc |  | Do not truncate output |

## Examples

Running docker stats on all running containers against a Linux daemon:

```console
$ docker stats

CONTAINER ID        NAME                                    CPU %               MEM USAGE / LIMIT     MEM %               NET I/O             BLOCK I/O           PIDS
b95a83497c91        awesome_brattain                        0.28%               5.629MiB / 1.952GiB   0.28%               916B / 0B           147kB / 0B          9
67b2525d8ad1        foobar                                  0.00%               1.727MiB / 1.952GiB   0.09%               2.48kB / 0B         4.11MB / 0B         2
```

If you don't specify a format string using --format, the following columns are shown.

| Column name | Description |
| --- | --- |
| CONTAINER ID and Name | the ID and name of the container |
| CPU % and MEM % | the percentage of the host's CPU and memory the container is using |
| MEM USAGE / LIMIT | the total memory the container is using, and the total amount of memory it is allowed to use |
| NET I/O | The amount of data the container has received and sent over its network interface |
| BLOCK I/O | The amount of data the container has written to and read from block devices on the host |
| PIDs | the number of processes or threads the container has created |

Running docker stats on multiple containers by name and id against a Linux daemon:

```console
$ docker stats awesome_brattain 67b2525d8ad1
```

Running docker stats on container with name nginx and getting output in json format:

```console
$ docker stats nginx --no-stream --format "{{ json . }}"
{"BlockIO":"0B / 13.3kB","CPUPerc":"0.03%","Container":"nginx","ID":"ed37317fbf42","MemPerc":"0.24%","MemUsage":"2.352MiB / 982.5MiB","Name":"nginx","NetIO":"539kB / 606kB","PIDs":"2"}
```

Running docker stats with customized format on all (running and stopped) containers:
