---
title: "docker network create"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/network/create
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker network create."
relates_to:
  - by-subject/docker-cli/general/docker-cli-network-create-2.md
---

# docker network create

> Source: https://docs.docker.com/reference/cli/docker/network/create · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker network create.

Description: Create a network.

Usage: docker network create [OPTIONS] NETWORK

## Description

Creates a new network. The DRIVER accepts bridge or overlay, which are the built-in network drivers. If you have installed a third party or your own custom network driver you can specify that DRIVER here also. If you don't specify the --driver option, the command automatically creates a bridge network for you.

When you install Docker Engine it creates a bridge network automatically. This network corresponds to the docker0 bridge that Docker Engine has traditionally relied on. When you launch a new container with docker run it automatically connects to this bridge network. You cannot remove this default bridge network, but you can create new ones using the network create command.

```console
$ docker network create -d bridge my-bridge-network
```

Bridge networks are isolated networks on a single Docker Engine installation. To create a network that spans multiple Docker hosts, you must enable Swarm mode and create an overlay network:

```console
$ docker network create --scope=swarm --attachable -d overlay my-multihost-network
```

By default, swarm-scoped networks do not allow manually started containers to be attached. The --attachable option disables this restriction, allowing both swarm services and manually started containers to attach to the overlay network.

Network names must be unique. The Docker daemon attempts to identify naming conflicts but this is not guaranteed.

### Overlay network limitations

Create overlay networks with /24 blocks (the default), which limits you to 256 IP addresses, when you create networks using the default VIP-based endpoint-mode. If you need more than 256 IP addresses, do not increase the IP block size. Either use dnsrr endpoint mode with an external load balancer, or use multiple smaller overlay networks.

## Options

| Option | Default | Description |
| --- | --- | --- |
| --attachable |  | API 1.25+. Enable manual container attachment |
| --aux-address |  | Auxiliary IPv4 or IPv6 addresses used by Network driver |
| --config-from |  | API 1.30+. The network from which to copy the configuration |
| --config-only |  | API 1.30+. Create a configuration only network |
| -d, --driver | bridge | Driver to manage the Network |
| --gateway |  | IPv4 or IPv6 Gateway for the master subnet |
| --ingress |  | API 1.29+. Create swarm routing-mesh network |
| --internal |  | Restrict external access to the network |
| --ip-range |  | Allocate container ip from a sub-range |
| --ipam-driver |  | IP Address Management Driver |
| --ipam-opt |  | Set IPAM driver specific options |
| --ipv4 | true | Enable or disable IPv4 address assignment |
| --ipv6 |  | Enable or disable IPv6 address assignment |
| --label |  | Set metadata on a network |
| -o, --opt |  | Set driver specific options |
| --scope |  | API 1.30+. Control the network's scope |
| --subnet |  | Subnet in CIDR format that represents a network segment |

## Connect containers

When you start a container, use the --network flag to connect it to a network:

```console
$ docker run -itd --network=mynet busybox
```

To add a container to a network after it is already running, use docker network connect.

## Specify advanced options

Docker Engine creates a non-overlapping subnetwork for the network by default. You can override this with --subnet. On a bridge network you can only create a single subnet:

```console
$ docker network create --driver=bridge --subnet=192.168.0.0/16 br0
```

You can also specify --gateway, --ip-range and --aux-address:

```console
$ docker network create \
  --driver=bridge \
  --subnet=172.28.0.0/16 \
  --ip-range=172.28.5.0/24 \
  --gateway=172.28.5.254 \
  br0
```

For overlay networks you can create multiple subnetworks. Subnets must not overlap, or the network create fails.

```console
$ docker network create -d overlay \
  --subnet=192.168.10.0/25 \
  --subnet=192.168.20.0/25 \
  --gateway=192.168.10.100 \
  --gateway=192.168.20.100 \
  my-multihost-network
```
