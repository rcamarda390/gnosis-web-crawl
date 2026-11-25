---
title: "docker container run"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run-2.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run.

| Description | Create and run a new container from an image |
| Usage | docker container run [OPTIONS] IMAGE [COMMAND] [ARG...] |
| Aliases<br>An alias is a short or memorable alternative for a longer command. | docker run |

## Description

The docker run command runs a command in a new container, pulling the image if needed and starting the container.

You can restart a stopped container with all its previous changes intact using docker start.
Use docker ps -a to view a list of all containers, including those that are stopped.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --add-host |  | Add a custom host-to-IP mapping (host:ip) |
| --annotation |  | API 1.43+<br>Add an annotation to the container (passed through to the OCI runtime) |
| -a, --attach |  | Attach to STDIN, STDOUT or STDERR |
| --blkio-weight |  | Block IO (relative weight), between 10 and 1000, or 0 to disable (default 0) |
| --blkio-weight-device |  | Block IO weight (relative device weight) |
| --cap-add |  | Add Linux capabilities |
| --cap-drop |  | Drop Linux capabilities |
| --cgroup-parent |  | Optional parent cgroup for the container |
| --cgroupns |  | API 1.41+<br>Cgroup namespace to use (host\|private)<br>'host': Run the container in the Docker host's cgroup namespace<br>'private': Run the container in its own private cgroup namespace<br>'': Use the cgroup namespace as configured by the<br>default-cgroupns-mode option on the daemon (default) |
| --cidfile |  | Write the container ID to the file |
| --cpu-count |  | CPU count (Windows only) |
| --cpu-percent |  | CPU percent (Windows only) |
| --cpu-period |  | Limit CPU CFS (Completely Fair Scheduler) period |
| --cpu-quota |  | Limit CPU CFS (Completely Fair Scheduler) quota |
| --cpu-rt-period |  | API 1.25+<br>Limit CPU real-time period in microseconds |
| --cpu-rt-runtime |  | API 1.25+<br>Limit CPU real-time runtime in microseconds |
| -c, --cpu-shares |  | CPU shares (relative weight) |
| --cpus |  | API 1.25+<br>Number of CPUs |
| --cpuset-cpus |  | CPUs in which to allow execution (0-3, 0,1) |
| --cpuset-mems |  | MEMs in which to allow execution (0-3, 0,1) |
| -d, --detach |  | Run container in background and print container ID |
| --detach-keys |  | Override the key sequence for detaching a container |
| --device |  | Add a host device to the container |
| --device-cgroup-rule |  | Add a rule to the cgroup allowed devices list |
| --device-read-bps |  | Limit read rate (bytes per second) from a device |
