---
title: "docker container attach: Override the detach sequence (--detach-keys)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/attach
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container attach: Override the detach sequence (--detach-keys)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-attach.md
---

# docker container attach

> Source: https://docs.docker.com/reference/cli/docker/container/attach · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container attach: Override the detach sequence (--detach-keys).

## Override the detach sequence (--detach-keys)

Use the --detach-keys option to override the Docker key sequence for detach. This is useful if the Docker default sequence conflicts with key sequence you use for other applications. To override the sequence for an individual container, use --detach-keys="<sequence>" with the docker attach command. The format of <sequence> is either a letter [a-Z], or the ctrl- combined with any of the following: a-z (a single lowercase alpha character), @ (at sign), [ (left bracket), \\ (two backward slashes), _ (underscore), ^ (caret). To configure a different default key sequence for all containers, see the Configuration file section of the docker reference.
