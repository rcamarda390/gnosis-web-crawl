---
title: "docker container run: Set ulimits in container (--ulimit)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Set ulimits in container (--ulimit)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-15.md
  - by-subject/docker-cli/general/docker-cli-container-run-17.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Set ulimits in container (--ulimit).

## Set ulimits in container (--ulimit)

Since setting ulimit settings in a container requires extra privileges not
available in the default container, you can set these using the --ulimit flag.
Specify --ulimit with a soft and hard limit in the format
<type>=<soft limit>[:<hard limit>]. For example:

```console
$ docker run --ulimit nofile=1024:1024 --rm debian sh -c "ulimit -n"
1024
```

> Note
>
> If you don't provide a hard limit value, Docker uses the soft limit value
> for both values. If you don't provide any values, they are inherited from
> the default ulimits set on the daemon.

> Note
>
> The as option is deprecated.
> In other words, the following script is not supported:
>
> ```console
> $ docker run -it --ulimit as=1024 fedora /bin/bash
> ```

#### Supported options for --ulimit:

| Option | Description |
| --- | --- |
| core | Maximum size of core files created (RLIMIT_CORE) |
| cpu | CPU time limit in seconds (RLIMIT_CPU) |
| data | Maximum data segment size (RLIMIT_DATA) |
| fsize | Maximum file size (RLIMIT_FSIZE) |
| locks | Maximum number of file locks (RLIMIT_LOCKS) |
| memlock | Maximum locked-in-memory address space (RLIMIT_MEMLOCK) |
| msgqueue | Maximum bytes in POSIX message queues (RLIMIT_MSGQUEUE) |
| nice | Maximum nice priority adjustment (RLIMIT_NICE) |
| nofile | Maximum number of open file descriptors (RLIMIT_NOFILE) |
| nproc | Maximum number of processes available (RLIMIT_NPROC) |
| rss | Maximum resident set size (RLIMIT_RSS) |
| rtprio | Maximum real-time scheduling priority (RLIMIT_RTPRIO) |
| rttime | Maximum real-time execution time (RLIMIT_RTTIME) |
| sigpending | Maximum number of pending signals (RLIMIT_SIGPENDING) |
| stack | Maximum stack size (RLIMIT_STACK) |

Docker sends the values to the appropriate OS syscall and doesn't perform any byte conversion.
Take this into account when setting the values.

#### For nproc usage

## Set ulimits in container (--ulimit) (cont. 1)

Be careful setting nproc with the ulimit flag as Linux uses nproc to set the
maximum number of processes available to a user, not to a container. For example, start four
containers with daemon user:

```console
$ docker run -d -u daemon --ulimit nproc=3 busybox top

$ docker run -d -u daemon --ulimit nproc=3 busybox top

$ docker run -d -u daemon --ulimit nproc=3 busybox top

$ docker run -d -u daemon --ulimit nproc=3 busybox top
```

The 4th container fails and reports a "\[8\] System error: resource temporarily unavailable" error.
This fails because the caller set nproc=3 resulting in the first three containers using up
the three processes quota set for the daemon user.
