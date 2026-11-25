---
title: "docker container create"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/create
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container create."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-create-2.md
---

# docker container create

> Source: https://docs.docker.com/reference/cli/docker/container/create · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container create.

Description: Create a new container.

Usage: docker container create [OPTIONS] IMAGE [COMMAND] [ARG...]

Aliases: docker create. An alias is a short or memorable alternative for a longer command.

## Description

The docker container create (or shorthand: docker create) command creates a new container from the specified image, without starting it.

When creating a container, the Docker daemon creates a writeable container layer over the specified image and prepares it for running the specified command. The container ID is then printed to STDOUT. This is similar to docker run -d except the container is never started. You can then use the docker container start (or shorthand: docker start) command to start the container at any point.

This is useful when you want to set up a container configuration ahead of time so that it's ready to start when you need it. The initial status of the new container is created.

The docker create command shares most of its options with the docker run command (which performs a docker create before starting it). Refer to the docker run CLI reference for details on the available flags and options.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --add-host |  | Add a custom host-to-IP mapping (host:ip) |
| --annotation |  | API 1.43+. Add an annotation to the container (passed through to the OCI runtime) |
| -a, --attach |  | Attach to STDIN, STDOUT or STDERR |
| --blkio-weight |  | Block IO (relative weight), between 10 and 1000, or 0 to disable (default 0) |
| --blkio-weight-device |  | Block IO weight (relative device weight) |
| --cap-add |  | Add Linux capabilities |
| --cap-drop |  | Drop Linux capabilities |
| --cgroup-parent |  | Optional parent cgroup for the container |
| --cgroupns |  | API 1.41+. Cgroup namespace to use (host, private). 'host': Run the container in the Docker host's cgroup namespace. 'private': Run the container in its own private cgroup namespace. '': Use the cgroup namespace as configured by the default-cgroupns-mode option on the daemon (default) |
| --cidfile |  | Write the container ID to the file |
| --cpu-count |  | CPU count (Windows only) |
| --cpu-percent |  | CPU percent (Windows only) |
| --cpu-period |  | Limit CPU CFS (Completely Fair Scheduler) period |
| --cpu-quota |  | Limit CPU CFS (Completely Fair Scheduler) quota |
| --cpu-rt-period |  | API 1.25+. Limit CPU real-time period in microseconds |
| --cpu-rt-runtime |  | API 1.25+. Limit CPU real-time runtime in microseconds |
| -c, --cpu-shares |  | CPU shares (relative weight) |
| --cpus |  | API 1.25+. Number of CPUs |
| --cpuset-cpus |  | CPUs in which to allow execution (0-3, 0,1) |
| --cpuset-mems |  | MEMs in which to allow execution (0-3, 0,1) |
| --device |  | Add a host device to the container |
| --device-cgroup-rule |  | Add a rule to the cgroup allowed devices list |
| --device-read-bps |  | Limit read rate (bytes per second) from a device |
| --device-read-iops |  | Limit read rate (IO per second) from a device |
| --device-write-bps |  | Limit write rate (bytes per second) to a device |
