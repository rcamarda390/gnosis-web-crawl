---
title: "docker system df"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/system/df
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker system df."
relates_to:
---

# docker system df

> Source: https://docs.docker.com/reference/cli/docker/system/df · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker system df.

Description: Show docker disk usage.

Usage: docker system df [OPTIONS]

## Description

The docker system df command displays information regarding the amount of disk space used by the Docker daemon.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --format |  | Format output using a custom template: 'table' prints output in table format with column headers (default); 'table TEMPLATE' prints output in table format using the given Go template; 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| -v, --verbose |  | Show detailed information on space usage |

## Examples

By default the command displays a summary of the data used:

```console
$ docker system df

TYPE                TOTAL               ACTIVE              SIZE                RECLAIMABLE
Images              5                   2                   16.43 MB            11.63 MB (70%)
Containers          2                   0                   212 B               212 B (100%)
Local Volumes       2                   1                   36 B                0 B (0%)
```

Use the -v, --verbose flag to get more detailed information:

```console
$ docker system df -v
```

The verbose output contains an images space usage table (SHARED SIZE, UNIQUE SIZE, CONTAINERS), a containers space usage table (LOCAL VOLUMES, SIZE, STATUS), and a local volumes space usage table (LINKS, SIZE).

- SHARED SIZE is the amount of space that an image shares with another one (i.e. their common data)
- UNIQUE SIZE is the amount of space that's only used by a given image
- SIZE is the virtual size of the image, it's the sum of SHARED SIZE and UNIQUE SIZE

Note: Network information isn't shown, because it doesn't consume disk space.
