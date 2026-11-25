---
title: "docker container run: Clean up (--rm)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Clean up (--rm)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-14.md
  - by-subject/docker-cli/general/docker-cli-container-run-16.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Clean up (--rm).

## Clean up (--rm)

By default, a container's file system persists even after the container exits.
This makes debugging a lot easier, since you can inspect the container's final
state and you retain all your data.

If you are running short-term foreground processes, these container file
systems can start to pile up. If you'd like Docker to automatically clean up
the container and remove the file system when the container exits, use the
--rm flag:

```text
--rm: Automatically remove the container and its associated anonymous volumes when it exits
```

> Note
>
> If you set the --rm flag, Docker also removes the anonymous volumes
> associated with the container when the container is removed. This is similar
> to running docker rm -v my-container. Only volumes that are specified
> without a name are removed. For example, when running the following command,
> volume /foo is removed, but not /bar:
>
> ```console
> $ docker run --rm -v /foo -v awesome:/bar busybox top
> ```
>
> Volumes inherited via --volumes-from are removed with the same logic:
> if the original volume was specified with a name it isn't removed.

## Add entries to container hosts file (--add-host)

You can add other hosts into a container's /etc/hosts file by using one or
more --add-host flags. This example adds a static address for a host named
my-hostname:

```console
$ docker run --add-host=my-hostname=8.8.8.8 --rm -it alpine

/ # ping my-hostname
PING my-hostname (8.8.8.8): 56 data bytes
64 bytes from 8.8.8.8: seq=0 ttl=37 time=93.052 ms
64 bytes from 8.8.8.8: seq=1 ttl=37 time=92.467 ms
64 bytes from 8.8.8.8: seq=2 ttl=37 time=92.252 ms
^C
--- my-hostname ping statistics ---
4 packets transmitted, 4 packets received, 0% packet loss
round-trip min/avg/max = 92.209/92.495/93.052 ms
```

You can wrap an IPv6 address in square brackets:

```console
$ docker run --add-host my-hostname=[2001:db8::33] --rm -it alpine
```

The --add-host flag supports a special host-gateway value that resolves to
the internal IP address of the host. This is useful when you want containers to
connect to services running on the host machine.

It's conventional to use host.docker.internal as the hostname referring to
host-gateway. Docker Desktop automatically resolves this hostname, see
Explore networking how-tos on Docker Desktop
and
Configure host gateway IP.

The following example shows how the special host-gateway value works. The
example runs an HTTP server that serves a file from host to container over the
host.docker.internal hostname, which resolves to the host's internal IP.

```console
$ echo "hello from host!" > ./hello
$ python3 -m http.server 8000
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
$ docker run \
  --add-host host.docker.internal=host-gateway \
  curlimages/curl -s host.docker.internal:8000/hello
hello from host!
```

The --add-host flag also accepts a : separator, for example:

```console
$ docker run --add-host=my-hostname:8.8.8.8 --rm -it alpine
```

## Logging drivers (--log-driver)

The container can have a different logging driver than the Docker daemon. Use
the --log-driver=<DRIVER> with the docker run command to configure the
container's logging driver.

To learn about the supported logging drivers and how to use them, refer to
Configure logging drivers.

To disable logging for a container, set the --log-driver flag to none:

```console
$ docker run --log-driver=none -d nginx:alpine
5101d3b7fe931c27c2ba0e65fd989654d297393ad65ae238f20b97a020e7295b
$ docker logs 5101d3b
Error response from daemon: configured logging driver does not support reading
```
