---
title: "docker image build: Options"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/build
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image build: Options."
relates_to:
  - by-subject/docker-cli/general/docker-cli-image-build.md
---

# docker image build

> Source: https://docs.docker.com/reference/cli/docker/image/build · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image build: Options.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --add-host |  | Add a custom host-to-IP mapping (host:ip) |
| --build-arg |  | Set build-time variables |
| --cache-from |  | Images to consider as cache sources |
| --cgroup-parent |  | Set the parent cgroup for the RUN instructions during build |
| --compress |  | Compress the build context using gzip |
| --cpu-period |  | Limit the CPU CFS (Completely Fair Scheduler) period |
| --cpu-quota |  | Limit the CPU CFS (Completely Fair Scheduler) quota |
| -c, --cpu-shares |  | CPU shares (relative weight) |
| --cpuset-cpus |  | CPUs in which to allow execution (0-3, 0,1) |
| --cpuset-mems |  | MEMs in which to allow execution (0-3, 0,1) |
| -f, --file |  | Name of the Dockerfile (Default is PATH/Dockerfile) |
| --force-rm |  | Always remove intermediate containers |
| --iidfile |  | Write the image ID to the file |
| --isolation |  | Container isolation technology |
| --label |  | Set metadata for an image |
| -m, --memory |  | Memory limit |
| --memory-swap |  | Swap limit equal to memory plus swap: -1 to enable unlimited swap |
| --network |  | API 1.25+. Set the networking mode for the RUN instructions during build |
| --no-cache |  | Do not use cache when building the image |
| --platform |  | API 1.38+. Set platform if server is multi-platform capable |
| --pull |  | Always attempt to pull a newer version of the image |
| -q, --quiet |  | Suppress the build output and print image ID on success |
| --rm | true | Remove intermediate containers after a successful build |
| --security-opt |  | Security options |
| --shm-size |  | Size of /dev/shm |
| --squash |  | API 1.25+. Experimental (daemon). Squash newly built layers into a single new layer |
| -t, --tag |  | Name and optionally a tag in the name:tag format |
| --target |  | Set the target build stage to build. |
| --ulimit |  | Ulimit options |

## Specify isolation technology for container (--isolation)

This option is useful when running Docker containers on Windows. On Linux, the only supported value is default, which uses Linux namespaces. On Microsoft Windows, you can specify these values:

| Value | Description |
| --- | --- |
| default | Use the value specified by the Docker daemon's --exec-opt. If the daemon does not specify an isolation technology, Microsoft Windows uses process as its default value. |
| process | Namespace isolation only. |
| hyperv | Hyper-V hypervisor partition-based isolation. |

## Optional security options (--security-opt)

This flag is only supported on a daemon running on Windows, and only supports the credentialspec option. The credentialspec must be in the format file://spec.txt or registry://keyname.

## Squash an image's layers (--squash) (experimental)

Note: The --squash option is an experimental feature, and should not be considered stable.

Once the image is built, this flag squashes the new layers into a new image with a single new layer. Squashing doesn't destroy any existing image, rather it creates a new image with the content of the squashed layers. The --squash flag preserves the build cache.

Squashing layers can be beneficial if your Dockerfile produces multiple layers modifying the same files. For most use cases, multi-stage builds are a better alternative.

Known limitations: the resulting image can't take advantage of layer sharing with other images, and may use significantly more space (sharing the base image is still supported). Squashing may have a negative impact on performance. Squashing an image that makes no filesystem changes (for example, a Dockerfile containing only ENV instructions) fails (see moby issue #33823).

Prerequisite: enable experimental mode by starting the daemon with --experimental or setting experimental: true in daemon.json.

```dockerfile
FROM busybox
RUN echo hello > /hello
RUN echo world >> /hello
RUN touch remove_me /remove_me
ENV HELLO=world
RUN rm /remove_me
```

```console
$ docker build --squash -t test .
```

After the build completes, docker history test shows a layer with COMMENT merge, and layers with name <missing> for the squashed steps.
