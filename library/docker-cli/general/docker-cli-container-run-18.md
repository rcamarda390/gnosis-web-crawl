---
title: "docker container run: Optional security options (--security-opt) (cont. 1)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Optional security options (--security-opt) (cont. 1)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-17.md
  - by-subject/docker-cli/general/docker-cli-container-run-19.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Optional security options (--security-opt) (cont. 1).

## Optional security options (--security-opt) (cont. 1)

> Note
>
> You would have to write policy defining a svirt_apache_t type.

To prevent your container processes from gaining additional privileges, you can
use the following command:

```console
$ docker run --security-opt no-new-privileges -it ubuntu bash
```

This means that commands that raise privileges such as su or sudo no longer work.
It also causes any seccomp filters to be applied later, after privileges have been dropped
which may mean you can have a more restrictive set of filters.
For more details, see the kernel documentation.

On Windows, you can use the --security-opt flag to specify the credentialspec option.
The credentialspec must be in the format file://spec.txt or registry://keyname.

## Stop container with timeout (--stop-timeout)

The --stop-timeout flag sets the number of seconds to wait for the container
to stop after sending the pre-defined (see --stop-signal) system call signal.
If the container does not exit after the timeout elapses, it's forcibly killed
with a SIGKILL signal.

If you set --stop-timeout to -1, no timeout is applied, and the daemon
waits indefinitely for the container to exit.

The Daemon determines the default, and is 10 seconds for Linux containers,
and 30 seconds for Windows containers.

## Specify isolation technology for container (--isolation)

This option is useful in situations where you are running Docker containers on
Windows. The --isolation=<value> option sets a container's isolation technology.
On Linux, the only supported is the default option which uses Linux namespaces.
These two commands are equivalent on Linux:

```console
$ docker run -d busybox top
$ docker run -d --isolation default busybox top
```

On Windows, --isolation can take one of these values:

| Value | Description |
| --- | --- |
| default | Use the value specified by the Docker daemon's --exec-opt or system default (see below). |
| process | Shared-kernel namespace isolation. |
| hyperv | Hyper-V hypervisor partition-based isolation. |

The default isolation on Windows server operating systems is process, and hyperv
on Windows client operating systems, such as Windows 10. Process isolation has better
performance, but requires that the image and host use the same kernel version.

On Windows server, assuming the default configuration, these commands are equivalent
and result in process isolation:

```powershell
PS C:\> docker run -d microsoft/nanoserver powershell echo process
PS C:\> docker run -d --isolation default microsoft/nanoserver powershell echo process
PS C:\> docker run -d --isolation process microsoft/nanoserver powershell echo process
```

If you have set the --exec-opt isolation=hyperv option on the Docker daemon, or
are running against a Windows client-based daemon, these commands are equivalent and
result in hyperv isolation:

```powershell
PS C:\> docker run -d microsoft/nanoserver powershell echo hyperv
PS C:\> docker run -d --isolation default microsoft/nanoserver powershell echo hyperv
PS C:\> docker run -d --isolation hyperv microsoft/nanoserver powershell echo hyperv
```
