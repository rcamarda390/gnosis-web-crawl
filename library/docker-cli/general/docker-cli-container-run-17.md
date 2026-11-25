---
title: "docker container run: Set umask for the container (--umask)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Set umask for the container (--umask)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-16.md
  - by-subject/docker-cli/general/docker-cli-container-run-18.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Set umask for the container (--umask).

## Set umask for the container (--umask)

The --umask flag sets the umask for the container's processes, which
controls the default permissions for files and directories created inside
the container. The value must be specified in octal notation. Leading zeros
are optional. For example, a umask of 022 creates new files with 644
permissions (-rw-r--r--) and new directories with 755 permissions
(drwxr-xr-x).

If you don't set the --umask flag, the OCI runtime applies its own
default umask. The default OCI runtime (runc) uses a default umask of
0022, but this value is implementation-defined and may vary between OCI
runtimes:

```console
$ docker run --rm busybox sh -c umask
0022
```

When the --umask flag is set, the value is included in the OCI process
configuration used for the container's entrypoint, for processes started
with docker exec, and for healthchecks. Whether an OCI runtime honors the
value depends on the runtime; runc honors the configured umask for
docker exec and for healthchecks.

To set a custom umask, use the --umask flag with an octal value:

```console
$ docker run --rm --umask 077 busybox sh -c umask
0077
```

The umask is also applied to processes started later with docker exec:

```console
$ docker run --rm -d --name umask-test --umask 077 busybox sleep 60
$ docker exec umask-test sh -c umask
0077
```

Setting the umask to 0 masks no permission bits, so files and directories
keep their full permissions. The following example creates a file and a
directory inside the container:

```console
$ docker run --rm --umask 0 busybox sh -c 'touch file && mkdir dir && stat -c "%a %n" file dir'
666 file
777 dir
```

## Stop container with signal (--stop-signal)

The --stop-signal flag sends the system call signal to the
container to exit. This signal can be a signal name in the format SIG<NAME>,
for instance SIGKILL, or an unsigned number that matches a position in the
kernel's syscall table, for instance 9.

The default value is defined by
STOPSIGNAL
in the image, or SIGTERM if the image has no STOPSIGNAL defined.

## Optional security options (--security-opt)

| Option | Description |
| --- | --- |
| --security-opt="label=user:USER" | Set the label user for the container |
| --security-opt="label=role:ROLE" | Set the label role for the container |
| --security-opt="label=type:TYPE" | Set the label type for the container |
| --security-opt="label=level:LEVEL" | Set the label level for the container |
| --security-opt="label=disable" | Turn off label confinement for the container |
| --security-opt="apparmor=PROFILE" | Set the apparmor profile to be applied to the container |
| --security-opt="no-new-privileges=true" | Disable container processes from gaining new privileges |
| --security-opt="seccomp=unconfined" | Turn off seccomp confinement for the container |
| --security-opt="seccomp=builtin" | Use the default (built-in) seccomp profile for the container. This can be used to enable seccomp for a container running on a daemon with a custom default profile set, or with seccomp disabled ("unconfined"). |
| --security-opt="seccomp=profile.json" | White-listed syscalls seccomp Json file to be used as a seccomp filter |
| --security-opt="systempaths=unconfined" | Turn off confinement for system paths (masked paths, read-only paths) for the container |

The --security-opt flag lets you override the default labeling scheme for a
container. Specifying the level in the following command allows you to share
the same content between containers.

```console
$ docker run --security-opt label=level:s0:c100,c200 -it fedora bash
```

> Note
>
> Automatic translation of MLS labels isn't supported.

To disable the security labeling for a container entirely, you can use
label=disable:

```console
$ docker run --security-opt label=disable -it ubuntu bash
```

If you want a tighter security policy on the processes within a container, you
can specify a custom type label. The following example runs a container
that's only allowed to listen on Apache ports:

```console
$ docker run --security-opt label=type:svirt_apache_t -it ubuntu bash
```
