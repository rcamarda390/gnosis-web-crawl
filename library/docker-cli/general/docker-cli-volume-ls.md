---
title: "docker volume ls"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/volume/ls
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker volume ls."
relates_to:
---

# docker volume ls

> Source: https://docs.docker.com/reference/cli/docker/volume/ls · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker volume ls.

Description: List volumes.

Usage: docker volume ls [OPTIONS]

Aliases: docker volume list. An alias is a short or memorable alternative for a longer command.

## Description

List all the volumes known to Docker. You can filter using the -f or --filter flag.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --cluster |  | API 1.42+. Swarm. Display only cluster volumes, and use cluster volume list formatting |
| -f, --filter |  | Provide filter values (e.g. dangling=true) |
| --format |  | Format output using a custom template: 'table' prints output in table format with column headers (default); 'table TEMPLATE' prints output in table format using the given Go template; 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| -q, --quiet |  | Only display volume names |

## Examples

### Create a volume

```console
$ docker volume create rosemary

rosemary

$ docker volume create tyler

tyler

$ docker volume ls

DRIVER              VOLUME NAME
local               rosemary
local               tyler
```

### Filtering (--filter)

The filtering flag (-f or --filter) format is of "key=value". If there is more than one filter, pass multiple flags (e.g., --filter "foo=bar" --filter "bif=baz").

The currently supported filters are:

- dangling (Boolean, true or false, 0 or 1): matches all volumes not referenced by any containers
- driver (a volume driver's name): matches volumes based on their driver
- label (label=<key> or label=<key>=<value>): matches volumes based on the presence of a label alone or a label and a value
- name (a volume's name): matches on all or part of a volume's name

```console
$ docker volume ls -f dangling=true
```

```console
$ docker volume ls -f driver=local
```

```console
$ docker volume ls --filter label=is-timelord
```

```console
$ docker volume ls --filter label=is-timelord=yes
```

Specifying multiple label filters produces an "and" search; all conditions should be met:

```console
$ docker volume ls --filter label=is-timelord=yes --filter label=is-timelord=no
```

```console
$ docker volume ls -f name=rose
```

### Format the output (--format)

The formatting options (--format) pretty-prints volumes output using a Go template.

| Placeholder | Description |
| --- | --- |
| .Name | Volume name |
| .Driver | Volume driver |
| .Scope | Volume scope (local, global) |
| .Mountpoint | The mount point of the volume on the host |
| .Labels | All labels assigned to the volume |
| .Label | Value of a specific label for this volume. For example {{.Label "project.version"}} |

```console
$ docker volume ls --format "{{.Name}}: {{.Driver}}"

vol1: local
vol2: local
vol3: local
```

To list all volumes in JSON format, use the json directive:

```console
$ docker volume ls --format json
```
