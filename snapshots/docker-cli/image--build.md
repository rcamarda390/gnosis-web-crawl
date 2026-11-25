# docker image build

Description: Build an image from a Dockerfile.

Usage: `docker image build [OPTIONS] PATH | URL | -`

Aliases: `docker build`, `docker builder build`. An alias is a short or memorable alternative for a longer command.

## Description

Important: This page refers to the legacy implementation of `docker build`, using the legacy (pre-BuildKit) build backend. This configuration is only relevant if you're building Windows containers. For information about the default `docker build`, using Buildx, see `docker buildx build`.

When building with legacy builder, images are created from a Dockerfile by running a sequence of commits. This process is inefficient and slow compared to using BuildKit, which is why this build strategy is deprecated for all use cases except for building Windows containers. It's still useful for building Windows containers because BuildKit doesn't yet have full feature parity for Windows.

Builds invoked with `docker build` use Buildx (and BuildKit) by default, unless you're running Docker Engine in Windows container mode, or you explicitly opt out of using BuildKit by setting the environment variable `DOCKER_BUILDKIT=0`.

The descriptions on this page only cover information that's exclusive to the legacy builder, and cases where behavior in the legacy builder deviates from behavior in BuildKit. For features and flags common to both, such as `--tag` and `--target`, refer to the `docker buildx build` documentation.

### Build context with the legacy builder

The build context is the positional argument you pass when invoking the build command. In the following example, the context is `.`, meaning the current working directory.

```console
$ docker build .
```

When using the legacy builder, the build context is sent over to the daemon in its entirety. With BuildKit, only the files you use in your builds are transmitted. The legacy builder doesn't calculate which files it needs beforehand. This means that for builds with a large context, context transfer can take a long time, even if you're only using a subset of the files included in the context. Use a `.dockerignore` file to exclude files and directories that you don't require in your build from being sent as part of the build context.

### Accessing paths outside the build context

The legacy builder will error out if you try to access files outside of the build context using relative paths in your Dockerfile:

```dockerfile
FROM alpine
COPY ../../some-dir .
```

```console
$ docker build .
...
Step 2/2 : COPY ../../some-dir .
COPY failed: forbidden path outside the build context: ../../some-dir ()
```

BuildKit on the other hand strips leading relative paths that traverse outside of the build context. Reusing the previous example, the path `COPY ../../some-dir .` evaluates to `COPY some-dir .` with BuildKit.

## Options

| Option | Default | Description |
| --- | --- | --- |
| `--add-host` |  | Add a custom host-to-IP mapping (`host:ip`) |
| `--build-arg` |  | Set build-time variables |
| `--cache-from` |  | Images to consider as cache sources |
| `--cgroup-parent` |  | Set the parent cgroup for the `RUN` instructions during build |
| `--compress` |  | Compress the build context using gzip |
| `--cpu-period` |  | Limit the CPU CFS (Completely Fair Scheduler) period |
| `--cpu-quota` |  | Limit the CPU CFS (Completely Fair Scheduler) quota |
| `-c, --cpu-shares` |  | CPU shares (relative weight) |
| `--cpuset-cpus` |  | CPUs in which to allow execution (0-3, 0,1) |
| `--cpuset-mems` |  | MEMs in which to allow execution (0-3, 0,1) |
| `-f, --file` |  | Name of the Dockerfile (Default is `PATH/Dockerfile`) |
| `--force-rm` |  | Always remove intermediate containers |
| `--iidfile` |  | Write the image ID to the file |
| `--isolation` |  | Container isolation technology |
| `--label` |  | Set metadata for an image |
| `-m, --memory` |  | Memory limit |
| `--memory-swap` |  | Swap limit equal to memory plus swap: -1 to enable unlimited swap |
| `--network` |  | API 1.25+. Set the networking mode for the `RUN` instructions during build |
| `--no-cache` |  | Do not use cache when building the image |
| `--platform` |  | API 1.38+. Set platform if server is multi-platform capable |
| `--pull` |  | Always attempt to pull a newer version of the image |
| `-q, --quiet` |  | Suppress the build output and print image ID on success |
| `--rm` | `true` | Remove intermediate containers after a successful build |
| `--security-opt` |  | Security options |
| `--shm-size` |  | Size of `/dev/shm` |
| `--squash` |  | API 1.25+. Experimental (daemon). Squash newly built layers into a single new layer |
| `-t, --tag` |  | Name and optionally a tag in the `name:tag` format |
| `--target` |  | Set the target build stage to build. |
| `--ulimit` |  | Ulimit options |

## Examples

### Specify isolation technology for container (--isolation)

This option is useful when running Docker containers on Windows. On Linux, the only supported value is `default`, which uses Linux namespaces. On Microsoft Windows, you can specify these values:

| Value | Description |
| --- | --- |
| `default` | Use the value specified by the Docker daemon's `--exec-opt`. If the daemon does not specify an isolation technology, Microsoft Windows uses `process` as its default value. |
| `process` | Namespace isolation only. |
| `hyperv` | Hyper-V hypervisor partition-based isolation. |

### Optional security options (--security-opt)

This flag is only supported on a daemon running on Windows, and only supports the `credentialspec` option. The `credentialspec` must be in the format `file://spec.txt` or `registry://keyname`.

### Squash an image's layers (--squash) (experimental)

Note: The `--squash` option is an experimental feature, and should not be considered stable.

Once the image is built, this flag squashes the new layers into a new image with a single new layer. Squashing doesn't destroy any existing image, rather it creates a new image with the content of the squashed layers. The `--squash` flag preserves the build cache.

Squashing layers can be beneficial if your Dockerfile produces multiple layers modifying the same files. For most use cases, multi-stage builds are a better alternative.

Known limitations: the resulting image can't take advantage of layer sharing with other images, and may use significantly more space (sharing the base image is still supported). Squashing may have a negative impact on performance. Squashing an image that makes no filesystem changes (for example, a Dockerfile containing only `ENV` instructions) fails (see moby issue #33823).

Prerequisite: enable experimental mode by starting the daemon with `--experimental` or setting `experimental: true` in `daemon.json`.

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

After the build completes, `docker history test` shows a layer with COMMENT `merge`, and layers with name `<missing>` for the squashed steps.
