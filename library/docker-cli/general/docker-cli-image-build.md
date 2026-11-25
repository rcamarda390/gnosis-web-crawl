---
title: "docker image build"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/image/build
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker image build."
relates_to:
  - by-subject/docker-cli/general/docker-cli-image-build-2.md
---

# docker image build

> Source: https://docs.docker.com/reference/cli/docker/image/build · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker image build.

Description: Build an image from a Dockerfile.

Usage: docker image build [OPTIONS] PATH | URL | -

Aliases: docker build, docker builder build. An alias is a short or memorable alternative for a longer command.

## Description

Important: This page refers to the legacy implementation of docker build, using the legacy (pre-BuildKit) build backend. This configuration is only relevant if you're building Windows containers. For information about the default docker build, using Buildx, see docker buildx build.

When building with legacy builder, images are created from a Dockerfile by running a sequence of commits. This process is inefficient and slow compared to using BuildKit, which is why this build strategy is deprecated for all use cases except for building Windows containers. It's still useful for building Windows containers because BuildKit doesn't yet have full feature parity for Windows.

Builds invoked with docker build use Buildx (and BuildKit) by default, unless you're running Docker Engine in Windows container mode, or you explicitly opt out of using BuildKit by setting the environment variable DOCKER_BUILDKIT=0.

The descriptions on this page only cover information that's exclusive to the legacy builder, and cases where behavior in the legacy builder deviates from behavior in BuildKit. For features and flags common to both, such as --tag and --target, refer to the docker buildx build documentation.

## Build context with the legacy builder

The build context is the positional argument you pass when invoking the build command. In the following example, the context is ., meaning the current working directory.

```console
$ docker build .
```

When using the legacy builder, the build context is sent over to the daemon in its entirety. With BuildKit, only the files you use in your builds are transmitted. The legacy builder doesn't calculate which files it needs beforehand. This means that for builds with a large context, context transfer can take a long time, even if you're only using a subset of the files included in the context. Use a .dockerignore file to exclude files and directories that you don't require in your build from being sent as part of the build context.

## Accessing paths outside the build context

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

BuildKit on the other hand strips leading relative paths that traverse outside of the build context. Reusing the previous example, the path COPY ../../some-dir . evaluates to COPY some-dir . with BuildKit.
