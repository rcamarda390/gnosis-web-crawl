---
title: "docker container inspect"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/inspect
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container inspect."
relates_to:
---

# docker container inspect

> Source: https://docs.docker.com/reference/cli/docker/container/inspect · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container inspect.

Description: Display detailed information on one or more containers.

Usage: docker container inspect [OPTIONS] CONTAINER [CONTAINER...]

## Description

Display detailed information on one or more containers.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -f, --format |  | Format output using a custom template: 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| -s, --size |  | Display total file sizes |
