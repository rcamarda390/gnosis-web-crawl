---
title: "docker container run: Mount volumes from container (--volumes-from)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Mount volumes from container (--volumes-from)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-9.md
  - by-subject/docker-cli/general/docker-cli-container-run-11.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Mount volumes from container (--volumes-from).

## Mount volumes from container (--volumes-from)

```console
$ docker run --volumes-from 777f7dc92da7 --volumes-from ba8c0c54f0f2:ro -i -t ubuntu pwd
```

The --volumes-from flag mounts all the defined volumes from the referenced
containers. You can specify more than one container by repetitions of the --volumes-from
argument. The container ID may be optionally suffixed with :ro or :rw to
mount the volumes in read-only or read-write mode, respectively. By default,
Docker mounts the volumes in the same mode (read write or read only) as
the reference container.

Labeling systems like SELinux require placing proper labels on volume
content mounted into a container. Without a label, the security system might
prevent the processes running inside the container from using the content. By
default, Docker does not change the labels set by the OS.

To change the label in the container context, you can add either of two suffixes
:z or :Z to the volume mount. These suffixes tell Docker to relabel file
objects on the shared volumes. The z option tells Docker that two containers
share the volume content. As a result, Docker labels the content with a shared
content label. Shared volume labels allow all containers to read/write content.
The Z option tells Docker to label the content with a private unshared label.
Only the current container can use a private volume.

## Detached mode (-d, --detach)

The --detach (or -d) flag starts a container as a background process that
doesn't occupy your terminal window. By design, containers started in detached
mode exit when the root process used to run the container exits, unless you
also specify the --rm option. If you use -d with --rm, the container is
removed when it exits or when the daemon exits, whichever happens first.

Don't pass a service x start command to a detached container. For example,
this command attempts to start the nginx service.

```console
$ docker run -d -p 80:80 my_image service nginx start
```

This succeeds in starting the nginx service inside the container. However, it
fails the detached container paradigm in that, the root process (service nginx start) returns and the detached container stops as designed. As a result, the
nginx service starts but can't be used. Instead, to start a process such as
the nginx web server do the following:

```console
$ docker run -d -p 80:80 my_image nginx -g 'daemon off;'
```

To do input/output with a detached container use network connections or shared
volumes. These are required because the container is no longer listening to the
command line where docker run was run.

## Override the detach sequence (--detach-keys)

Use the --detach-keys option to override the Docker key sequence for detach.
This is useful if the Docker default sequence conflicts with key sequence you
use for other applications. There are two ways to define your own detach key
sequence, as a per-container override or as a configuration property on your
entire configuration.

To override the sequence for an individual container, use the
--detach-keys="<sequence>" flag with the docker attach command. The format of
the <sequence> is either a letter \[a-Z\], or the ctrl- combined with any of
the following:

- a-z (a single lowercase alpha character )
- @ (at sign)
- [ (left bracket)
- \ (two backward slashes)
- _ (underscore)
- ^ (caret)

These a, ctrl-a, X, or ctrl-\ values are all examples of valid key
sequences. To configure a different configuration default key sequence for all
containers, see
Configuration file section.
