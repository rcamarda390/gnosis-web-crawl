---
title: "docker network ls"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/network/ls
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker network ls."
relates_to:
---

# docker network ls

> Source: https://docs.docker.com/reference/cli/docker/network/ls · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker network ls.

Description: List networks.

Usage: docker network ls [OPTIONS]

Aliases: docker network list. An alias is a short or memorable alternative for a longer command.

## Description

Lists all the networks the Engine daemon knows about. This includes the networks that span across multiple hosts in a cluster.

## Options

| Option | Default | Description |
| --- | --- | --- |
| -f, --filter |  | Provide filter values (e.g. driver=bridge) |
| --format |  | Format output using a custom template: 'table' prints output in table format with column headers (default); 'table TEMPLATE' prints output in table format using the given Go template; 'json' prints in JSON format; 'TEMPLATE' prints output using the given Go template. Refer to https://docs.docker.com/go/formatting/ for more information about formatting output with templates |
| --no-trunc |  | Do not truncate the output |
| -q, --quiet |  | Only display network IDs |

## List all networks

```console
$ docker network ls
NETWORK ID          NAME                DRIVER          SCOPE
7fca4eb8c647        bridge              bridge          local
9f904ee27bf5        none                null            local
cf03ee007fb4        host                host            local
78b03ee04fc4        multi-host          overlay         swarm
```

## List networks without truncating the ID column (--no-trunc)

```console
$ docker network ls --no-trunc
```

## Filtering (--filter)

The filtering flag (-f or --filter) format is a key=value pair. Multiple filter flags are combined as an OR filter. For example, -f type=custom -f type=builtin returns both custom and builtin networks.

The currently supported filters are:

- driver
- id (network's id)
- label (label=<key> or label=<key>=<value>)
- name (network's name)
- scope (swarm|global|local)
- type (custom|builtin)

```console
$ docker network ls --filter driver=bridge
```

```console
$ docker network ls --filter id=95e
```

```console
$ docker network ls -f "label=usage=prod"
```

```console
$ docker network ls --filter name=foo
```

```console
$ docker network ls --filter scope=swarm
```

The type filter supports two values: builtin displays predefined networks (bridge, none, host), whereas custom displays user defined networks.

```console
$ docker network ls --filter type=custom
```

To delete all user defined networks in batch:

```console
$ docker network rm `docker network ls --filter type=custom -q`
```

A warning will be issued when trying to remove a network that has containers attached.

## Format the output (--format)

The formatting options (--format) pretty-print networks output using a Go template.

| Placeholder | Description |
| --- | --- |
| .ID | Network ID |
| .Name | Network name |
| .Driver | Network driver |
| .Scope | Network scope (local, global) |
| .IPv6 | Whether IPv6 is enabled on the network or not. |
| .Internal | Whether the network is internal or not. |
| .Labels | All labels assigned to the network. |
| .Label | Value of a specific label for this network. For example {{.Label "project.version"}} |
| .CreatedAt | Time when the network was created |

```console
$ docker network ls --format "{{.ID}}: {{.Driver}}"
```

```console
$ docker network ls --format json
```
