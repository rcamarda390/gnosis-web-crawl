---
title: "docker container run: Add host device to container (--device) (cont. 2)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Add host device to container (--device) (cont. 2)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-11.md
  - by-subject/docker-cli/general/docker-cli-container-run-13.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Add host device to container (--device) (cont. 2).

## Add host device to container (--device) (cont. 2)

```console
$ docker run --device=vendor.com/class=device-name --rm -it ubuntu
```

This starts an ubuntu container with access to the specified CDI device,
vendor.com/class=device-name, assuming that:

- A valid CDI specification (JSON or YAML file) for the requested device is
available on the system running the daemon, in one of the configured CDI
specification directories.
- The CDI feature has been enabled in the daemon; see
[Enable CDI\
devices](https://docs.docker.com/reference/cli/dockerd/#configure-cdi-devices).

## Attach to STDIN/STDOUT/STDERR (-a, --attach)

The --attach (or -a) flag tells docker run to bind to the container's
STDIN, STDOUT or STDERR. This makes it possible to manipulate the output
and input as needed. You can specify to which of the three standard streams
(STDIN, STDOUT, STDERR) you'd like to connect instead, as in:

```console
$ docker run -a stdin -a stdout -i -t ubuntu /bin/bash
```

The following example pipes data into a container and prints the container's ID
by attaching only to the container's STDIN.

```console
$ echo "test" | docker run -i -a stdin ubuntu cat -
```

The following example doesn't print anything to the console unless there's an
error because output is only attached to the STDERR of the container. The
container's logs still store what's written to STDERR and STDOUT.

```console
$ docker run -a stderr ubuntu echo test
```

The following example shows a way of using --attach to pipe a file into a
container. The command prints the container's ID after the build completes and
you can retrieve the build logs using docker logs. This is useful if you need
to pipe a file or something else into a container and retrieve the container's
ID once the container has finished running.

```console
$ cat somefile | docker run -i -a stdin mybuilder dobuild
```

> Note
>
> A process running as PID 1 inside a container is treated specially by
> Linux: it ignores any signal with the default action. So, the process
> doesn't terminate on SIGINT or SIGTERM unless it's coded to do so.

See also
the docker cp command.

## Keep STDIN open (-i, --interactive)

The --interactive (or -i) flag keeps the container's STDIN open, and lets
you send input to the container through standard input.

```console
$ echo hello | docker run --rm -i busybox cat
hello
```

The -i flag is most often used together with the --tty flag to bind the I/O
streams of the container to a pseudo terminal, creating an interactive terminal
session for the container. See Allocate a pseudo-TTY for more examples.

```console
$ docker run -it debian
root@10a3e71492b0:/# factor 90
90: 2 3 3 5
root@10a3e71492b0:/# exit
exit
```

Using the -i flag on its own allows for composition, such as piping input to
containers:

```console
$ docker run --rm -i busybox echo "foo bar baz" \
  | docker run --rm -i busybox awk '{ print $2 }' \
  | docker run --rm -i busybox rev
rab
```

## Specify an init process

You can use the --init flag to indicate that an init process should be used as
the PID 1 in the container. Specifying an init process ensures the usual
responsibilities of an init system, such as reaping zombie processes, are
performed inside the created container.

The default init process used is the first docker-init executable found in the
system path of the Docker daemon process. This docker-init binary, included in
the default installation, is backed by tini.
