---
title: "docker container run: IPC settings (--ipc)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: IPC settings (--ipc)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-4.md
  - by-subject/docker-cli/general/docker-cli-container-run-6.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: IPC settings (--ipc).

## IPC settings (--ipc)

```text
--ipc="MODE"  : Set the IPC mode for the container
```

The --ipc flag accepts the following values:

| Value | Description |
| --- | --- |
| "" | Use daemon's default. |
| "none" | Own private IPC namespace, with /dev/shm not mounted. |
| "private" | Own private IPC namespace. |
| "shareable" | Own private IPC namespace, with a possibility to share it with other containers. |
| "container:< _name-or-ID_ >" | Join another ("shareable") container's IPC namespace. |
| "host" | Use the host system's IPC namespace. |

If not specified, daemon default is used, which can either be "private"
or "shareable", depending on the daemon version and configuration.

System V interprocess communication (IPC)
namespaces provide separation of named shared memory segments, semaphores and
message queues.

Shared memory segments are used to accelerate inter-process communication at
memory speed, rather than through pipes or through the network stack. Shared
memory is commonly used by databases and custom-built (typically C/OpenMPI,
C++/using boost libraries) high performance applications for scientific
computing and financial services industries. If these types of applications
are broken into multiple containers, you might need to share the IPC mechanisms
of the containers, using "shareable" mode for the main (i.e. "donor")
container, and "container:<donor-name-or-ID>" for other containers.

## Escalate container privileges (--privileged)

The --privileged flag gives the following capabilities to a container:

- Enables all Linux kernel capabilities
- Disables the default seccomp profile
- Disables the default AppArmor profile
- Disables the SELinux process label
- Grants access to all host devices
- Makes /sys read-write
- Makes cgroups mounts read-write

In other words, the container can then do almost everything that the host can
do. This flag exists to allow special use-cases, like running Docker within
Docker.

> Warning
>
> Use the --privileged flag with caution.
> A container with --privileged is not a securely sandboxed process.
> Containers in this mode can get a root shell on the host
> and take control over the system.
>
> For most use cases, this flag should not be the preferred solution.
> If your container requires escalated privileges,
> you should prefer to explicitly grant the necessary permissions,
> for example by adding individual kernel capabilities with --cap-add.
>
> For more information, see
> Runtime privilege and Linux capabilities

The following example doesn't work, because by default, Docker drops most
potentially dangerous kernel capabilities, including CAP_SYS_ADMIN(which is
required to mount filesystems).

```console
$ docker run -t -i --rm ubuntu bash
root@bc338942ef20:/# mount -t tmpfs none /mnt
mount: permission denied
```

It works when you add the --privileged flag:

```console
$ docker run -t -i --privileged ubuntu bash
root@50e3f57e16e6:/# mount -t tmpfs none /mnt
root@50e3f57e16e6:/# df -h
Filesystem      Size  Used Avail Use% Mounted on
none            1.9G     0  1.9G   0% /mnt
```

## Set working directory (-w, --workdir)

```console
$ docker run -w /path/to/dir/ ubuntu pwd
```

The -w option runs the command executed inside the directory specified, in this example,
/path/to/dir/. If the path doesn't exist, Docker creates it inside the container.

## Set storage driver options per container (--storage-opt)

```console
$ docker run -it --storage-opt size=120G fedora /bin/bash
```

This (size) constraints the container filesystem size to 120G at creation time.
This option is only available for the btrfs, overlay2, windowsfilter,
and zfs storage drivers.

For the overlay2 storage driver, the size option is only available if the
backing filesystem is xfs and mounted with the pquota mount option.
Under these conditions, you can pass any size less than the backing filesystem size.

For the windowsfilter, btrfs, and zfs storage drivers, you cannot pass a
size less than the Default BaseFS Size.
