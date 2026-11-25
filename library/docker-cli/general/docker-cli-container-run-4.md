---
title: "docker container run: PID settings (--pid)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: PID settings (--pid)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-3.md
  - by-subject/docker-cli/general/docker-cli-container-run-5.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: PID settings (--pid).

## PID settings (--pid)

```text
--pid=""  : Set the PID (Process) Namespace mode for the container,
             'container:<name|id>': joins another container's PID namespace
             'host': use the host's PID namespace inside the container
```

By default, all containers have the PID namespace enabled.

PID namespace provides separation of processes. The PID Namespace removes the
view of the system processes, and allows process ids to be reused including
PID 1.

In certain cases you want your container to share the host's process namespace,
allowing processes within the container to see all of the processes on the
system. For example, you could build a container with debugging tools like
strace or gdb, but want to use these tools when debugging processes within
the container.

#### Example: run htop inside a container

To run htop in a container that shares the process namespac of the host:

1. Run an alpine container with the --pid=host option:

```console
$ docker run --rm -it --pid=host alpine
```

2. Install htop in the container:

```console
/ # apk add --quiet htop
```

3. Invoke the htop command.

```console
/ # htop
```

#### Example, join another container's PID namespace

Joining another container's PID namespace can be useful for debugging that
container.

1. Start a container running a Redis server:

```console
$ docker run --rm --name my-nginx -d nginx:alpine
```

2. Run an Alpine container that attaches the --pid namespace to the
my-nginx container:

```console
$ docker run --rm -it --pid=container:my-nginx
     --cap-add SYS_PTRACE
     --security-opt seccomp=unconfined
     alpine
```

3. Install strace in the Alpine container:

```console
/ # apk add strace
```

4. Attach to process 1, the process ID of the my-nginx container:

```console
/ # strace -p 1
strace: Process 1 attached
```

## Disable namespace remapping for a container (--userns)

If you enable user namespaces on the daemon,
all containers are started with user namespaces enabled by default.
To disable user namespace remapping for a specific container,
you can set the --userns flag to host.

```console
docker run --userns=host hello-world
```

host is the only valid value for the --userns flag.

For more information, refer to
Isolate containers with a user namespace.

## UTS settings (--uts)

```text
--uts=""  : Set the UTS namespace mode for the container
            'host': use the host's UTS namespace inside the container
```

The UTS namespace is for setting the hostname and the domain that's visible to
running processes in that namespace. By default, all containers, including
those with --network=host, have their own UTS namespace. Setting --uts to
host results in the container using the same UTS namespace as the host.

> Note
>
> Docker disallows combining the --hostname and --domainname flags with
> --uts=host. This is to prevent containers running in the host's UTS
> namespace from attempting to change the hosts' configuration.

You may wish to share the UTS namespace with the host if you would like the
hostname of the container to change as the hostname of the host changes. A more
advanced use case would be changing the host's hostname from a container.
