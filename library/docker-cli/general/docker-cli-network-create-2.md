---
title: "docker network create: Bridge driver options"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/network/create
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker network create: Bridge driver options."
relates_to:
  - by-subject/docker-cli/general/docker-cli-network-create.md
---

# docker network create

> Source: https://docs.docker.com/reference/cli/docker/network/create · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker network create: Bridge driver options.

## Bridge driver options

When creating a custom bridge network, these additional options can be passed. Some have equivalent daemon flags for the default docker0 bridge:

| Network create option | Daemon option for docker0 | Description |
| --- | --- | --- |
| com.docker.network.bridge.name | - | Bridge name to be used when creating the Linux bridge |
| com.docker.network.bridge.enable_ip_masquerade | --ip-masq | Enable IP masquerading |
| com.docker.network.bridge.enable_icc | --icc | Enable or Disable Inter Container Connectivity |
| com.docker.network.bridge.host_binding_ipv4 | --ip | Default IP when binding container ports |
| com.docker.network.driver.mtu | --mtu | Set the containers network MTU |
| com.docker.network.container_iface_prefix | - | Set a custom prefix for container interfaces |

```console
$ docker network create \
    -o "com.docker.network.bridge.host_binding_ipv4"="172.19.0.1" \
    simple-network
```

## Network internal mode (--internal)

Containers on an internal network may communicate between each other, but not with any other network, as no default route is configured and firewall rules drop all traffic to or from other networks. By default, when you connect a container to an overlay network, Docker also connects a bridge network to it to provide external connectivity. Use --internal to create an externally isolated overlay network.

## Network ingress mode (--ingress)

You can create the network used to provide the routing-mesh in the swarm cluster by specifying --ingress. Only one ingress network can be created at a time. It can be removed only if no services depend on it.

```console
$ docker network create -d overlay \
  --subnet=10.11.0.0/16 \
  --ingress \
  --opt com.docker.network.driver.mtu=9216 \
  --opt encrypted=true \
  my-ingress-network
```

## Run services on predefined networks

You can create services on the predefined Docker networks bridge and host:

```console
$ docker service create --name my-service \
  --network host \
  --replicas 2 \
  busybox top
```

## Swarm networks with local scope drivers

You can create a swarm network with local scope network drivers by promoting the network scope to swarm during creation. You can then use this network when creating services:

```console
$ docker network create -d bridge \
  --scope swarm \
  --attachable \
  swarm-network
```
