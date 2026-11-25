---
title: "docker network connect"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/network/connect
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker network connect."
relates_to:
---

# docker network connect

> Source: https://docs.docker.com/reference/cli/docker/network/connect · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker network connect.

Description: Connect a container to a network.

Usage: docker network connect [OPTIONS] NETWORK CONTAINER

## Description

Connects a container to a network. You can connect a container by name or by ID. Once connected, the container can communicate with other containers in the same network.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --alias |  | Add network-scoped alias for the container |
| --driver-opt |  | Driver options for the network |
| --gw-priority |  | Highest gw-priority provides the default gateway. Accepts positive and negative values. |
| --ip |  | IPv4 address (e.g., 172.30.100.104) |
| --ip6 |  | IPv6 address (e.g., 2001:db8::33) |
| --link |  | Add link to another container |
| --link-local-ip |  | Add a link-local address for the container |

## Connect a running container to a network

```console
$ docker network connect multi-host-network container1
```

## Connect a container to a network when it starts

You can also use the docker run --network=<network-name> option to start a container and immediately connect it to a network.

```console
$ docker run -itd --network=multi-host-network busybox
```

## Specify the IP address a container will use on a given network (--ip)

```console
$ docker network connect --ip 10.10.36.122 multi-host-network container2
```

## Use the legacy --link option (--link)

```console
$ docker network connect --link container1:c1 multi-host-network container2
```

## Create a network alias for a container (--alias)

The --alias option resolves the container by another name in the network being connected to.

```console
$ docker network connect --alias db --alias mysql multi-host-network container2
```

## Set sysctls for a container's interface (--driver-opt)

sysctl settings that start with net.ipv4. and net.ipv6. can be set per-interface using --driver-opt label com.docker.network.endpoint.sysctls. The name of the interface must be replaced by IFNAME.

```console
$ docker network connect --driver-opt=\"com.docker.network.endpoint.sysctls=net.ipv4.conf.IFNAME.log_martians=1,net.ipv4.conf.IFNAME.forwarding=0\" multi-host-network container2
```

Note: Network drivers may restrict the sysctl settings that can be modified.

## Network implications of stopping, pausing, or restarting containers

A container connects to its configured networks when it runs. If specified, the container's IP address(es) is reapplied when a stopped container is restarted. If the IP address is no longer available, the container fails to start. One way to guarantee that the IP address is available is to specify an --ip-range when creating the network, and choose the static IP address(es) from outside that range.

```console
$ docker network create --subnet 172.20.0.0/16 --ip-range 172.20.240.0/20 multi-host-network
```

```console
$ docker network connect --ip 172.20.128.2 multi-host-network container2
```

Once connected in network, containers can communicate using only another container's IP address or name. A container can be connected to one or more networks, and the networks need not be the same type.
