---
title: "docker container run: Options (cont. 3)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Options (cont. 3)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-2.md
  - by-subject/docker-cli/general/docker-cli-container-run-4.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Options (cont. 3).

## Options (cont. 3)

| Option | Default | Description |
| --- | --- | --- |
| --shm-size |  | Size of /dev/shm |
| --sig-proxy | true | Proxy received signals to the process |
| --stop-signal |  | Signal to stop the container |
| --stop-timeout |  | API 1.25+<br>Timeout (in seconds) to stop a container |
| --storage-opt |  | Storage driver options for the container |
| --sysctl |  | Sysctl options |
| --tmpfs |  | Mount a tmpfs directory |
| -t, --tty |  | Allocate a pseudo-TTY |
| --ulimit |  | Ulimit options |
| --umask | `` | API 1.56+<br>Set umask for the container |
| --use-api-socket |  | Bind mount Docker API socket and required auth |
| -u, --user |  | Username or UID (format: <name\|uid>\[:<group\|gid>\]) |
| --userns |  | User namespace to use |
| --uts |  | UTS namespace to use |
| -v, --volume |  | Bind mount a volume |
| --volume-driver |  | Optional volume driver for the container |
| --volumes-from |  | Mount volumes from the specified container(s) |
| -w, --workdir |  | Working directory inside the container |

## Assign name (--name)

The --name flag lets you specify a custom identifier for a container. The
following example runs a container named test using the nginx:alpine image
in detached mode.

```console
$ docker run --name test -d nginx:alpine
4bed76d3ad428b889c56c1ecc2bf2ed95cb08256db22dc5ef5863e1d03252a19
$ docker ps
CONTAINER ID   IMAGE          COMMAND                  CREATED        STATUS                  PORTS     NAMES
4bed76d3ad42   nginx:alpine   "/docker-entrypoint.…"   1 second ago   Up Less than a second   80/tcp    test
```

You can reference the container by name with other commands. For example, the
following commands stop and remove a container named test:

```console
$ docker stop test
test
$ docker rm test
test
```

If you don't specify a custom name using the --name flag, the daemon assigns
a randomly generated name, such as vibrant_cannon, to the container. Using a
custom-defined name provides the benefit of having an easy-to-remember ID for a
container.

Moreover, if you connect the container to a user-defined bridge network, other
containers on the same network can refer to the container by name via DNS.

```console
$ docker network create mynet
cb79f45948d87e389e12013fa4d969689ed2c3316985dd832a43aaec9a0fe394
$ docker run --name test --net mynet -d nginx:alpine
58df6ecfbc2ad7c42d088ed028d367f9e22a5f834d7c74c66c0ab0485626c32a
$ docker run --net mynet busybox:latest ping test
PING test (172.18.0.2): 56 data bytes
64 bytes from 172.18.0.2: seq=0 ttl=64 time=0.073 ms
64 bytes from 172.18.0.2: seq=1 ttl=64 time=0.411 ms
64 bytes from 172.18.0.2: seq=2 ttl=64 time=0.319 ms
64 bytes from 172.18.0.2: seq=3 ttl=64 time=0.383 ms
...
```

## Capture container ID (--cidfile)

To help with automation, you can have Docker write the container ID out to a
file of your choosing. This is similar to how some programs might write out
their process ID to a file (you might've seen them as PID files):

```console
$ docker run --cidfile /tmp/docker_test.cid ubuntu echo "test"
```

This creates a container and prints test to the console. The cidfile
flag makes Docker attempt to create a new file and write the container ID to it.
If the file exists already, Docker returns an error. Docker closes this
file when docker run exits.
