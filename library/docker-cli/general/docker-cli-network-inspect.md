---
title: "docker network inspect"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/network/inspect
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker network inspect."
relates_to:
---

# docker network inspect

> Source: https://docs.docker.com/reference/cli/docker/network/inspect · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker network inspect.

Description: Display detailed information on one or more networks.

Usage: docker network inspect [OPTIONS] NETWORK [NETWORK...]

## Description

Returns information about one or more networks. By default, this command renders all results in a JSON object.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -f, --format |  | Format output using a custom template: 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| -v, --verbose |  | Verbose output for diagnostics |
