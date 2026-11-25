---
title: "docker container run: Allocate a pseudo-TTY (-t, --tty)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Allocate a pseudo-TTY (-t, --tty)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-12.md
  - by-subject/docker-cli/general/docker-cli-container-run-14.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Allocate a pseudo-TTY (-t, --tty).

## Allocate a pseudo-TTY (-t, --tty)

The --tty (or -t) flag attaches a pseudo-TTY to the container, connecting
your terminal to the I/O streams of the container. Allocating a pseudo-TTY to
the container means that you get access to input and output feature that TTY
devices provide.

For example, the following command runs the passwd command in a debian
container, to set a new password for the root user.

```console
$ docker run -i debian passwd root
New password: karjalanpiirakka9
Retype new password: karjalanpiirakka9
passwd: password updated successfully
```

If you run this command with only the -i flag (which lets you send text to
STDIN of the container), the passwd prompt displays the password in plain
text. However, if you try the same thing but also adding the -t flag, the
password is hidden:

```console
$ docker run -it debian passwd root
New password:
Retype new password:
passwd: password updated successfully
```

This is because passwd can suppress the output of characters to the terminal
using the echo-off TTY feature.

You can use the -t flag without -i flag. This still allocates a pseudo-TTY
to the container, but with no way of writing to STDIN. The only time this
might be useful is if the output of the container requires a TTY environment.

## Specify custom cgroups

Using the --cgroup-parent flag, you can pass a specific cgroup to run a
container in. This allows you to create and manage cgroups on their own. You can
define custom resources for those cgroups and put containers under a common
parent group.

## Using dynamically created devices (--device-cgroup-rule)

Docker assigns devices available to a container at creation time. The
assigned devices are added to the cgroup.allow file and
created into the container when it runs. This poses a problem when
you need to add a new device to running container.

One solution is to add a more permissive rule to a container
allowing it access to a wider range of devices. For example, supposing
the container needs access to a character device with major 42 and
any number of minor numbers (added as new devices appear), add the
following rule:

```console
$ docker run -d --device-cgroup-rule='c 42:* rmw' --name my-container my-image
```

Then, a user could ask udev to execute a script that would docker exec my-container mknod newDevX c 42 <minor>
the required device when it is added.

> Note
>
> You still need to explicitly add initially present devices to the
> docker run / docker create command.

## Access an NVIDIA GPU

The --gpus flag allows you to access NVIDIA GPU resources. First you need to
install the nvidia-container-runtime.

> Note
>
> You can also specify a GPU as a CDI device with the --device flag, see
> CDI devices.

Read
Specify a container's resources
for more information.

To use --gpus, specify which GPUs (or all) to use. If you provide no value, Docker uses all
available GPUs. The example below exposes all available GPUs.

```console
$ docker run -it --rm --gpus all ubuntu nvidia-smi
```

Use the device option to specify GPUs. The example below exposes a specific
GPU.

```console
$ docker run -it --rm --gpus device=GPU-3a23c669-1f69-c64e-cf85-44e9b07e7a2a ubuntu nvidia-smi
```

The example below exposes the first and third GPUs.

```console
$ docker run -it --rm --gpus '"device=0,2"' ubuntu nvidia-smi
```
