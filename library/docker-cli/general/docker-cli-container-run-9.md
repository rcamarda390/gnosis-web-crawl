---
title: "docker container run: Connect a container to a network (--network)"
category: general
audience: agent
tags: ["docker-cli"]
source_url: https://docs.docker.com/reference/cli/docker/container/run
last_reviewed: 2026-11-25
verified_against: "docs.docker.com CLI reference snapshot 2026-10-19"
task: "Use docker container run: Connect a container to a network (--network)."
relates_to:
  - by-subject/docker-cli/general/docker-cli-container-run.md
  - by-subject/docker-cli/general/docker-cli-container-run-8.md
  - by-subject/docker-cli/general/docker-cli-container-run-10.md
---

# docker container run

> Source: https://docs.docker.com/reference/cli/docker/container/run · Verified against: docs.docker.com CLI reference snapshot 2026-10-19 · Last reviewed: 2026-11-25 · Task: Use docker container run: Connect a container to a network (--network).

## Connect a container to a network (--network)

To start a container and connect it to a network, use the --network option.

If you want to add a running container to a network use the docker network connect subcommand.

You can connect multiple containers to the same network. Once connected, the
containers can communicate using only another container's IP address
or name. For overlay networks or custom plugins that support multi-host
connectivity, containers connected to the same multi-host network but launched
from different Engines can also communicate in this way.

> Note
>
> The default bridge network only allows containers to communicate with each other using
> internal IP addresses. User-created bridge networks provide DNS resolution between
> containers using container names.

You can disconnect a container from a network using the docker network disconnect command.

The following commands create a network named my-net and add a busybox container
to the my-net network.

```console
$ docker network create my-net
$ docker run -itd --network=my-net busybox
```

You can also choose the IP addresses for the container with --ip and --ip6
flags when you start the container on a user-defined network. To assign a
static IP to containers, you must specify subnet block for the network.

```console
$ docker network create --subnet 192.0.2.0/24 my-net
$ docker run -itd --network=my-net --ip=192.0.2.69 busybox
```

To connect the container to more than one network, repeat the --network option.

```console
$ docker network create --subnet 192.0.2.0/24 my-net1
$ docker network create --subnet 192.0.3.0/24 my-net2
$ docker run -itd --network=my-net1 --network=my-net2 busybox
```

To specify options when connecting to more than one network, use the extended syntax
for the --network flag. Comma-separated options that can be specified in the extended
--network syntax are:

## Connect a container to a network (--network) (cont. 1)

| Option | Top-level Equivalent | Description |
| --- | --- | --- |
| name |  | The name of the network (mandatory) |
| alias | --network-alias | Add network-scoped alias for the container |
| ip | --ip | IPv4 address (e.g., 172.30.100.104) |
| ip6 | --ip6 | IPv6 address (e.g., 2001:db8::33) |
| mac-address | --mac-address | Container MAC address (e.g., 92:d0:c6:0a:29:33) |
| link-local-ip | --link-local-ip | Container IPv4/IPv6 link-local addresses |
| driver-opt | docker network connect --driver-opt | Network driver options |
| gw-priority |  | Highest gw-priority provides the default gateway. Accepts positive and negative values. |

```console
$ docker network create --subnet 192.0.2.0/24 my-net1
$ docker network create --subnet 192.0.3.0/24 my-net2
$ docker run -itd --network=name=my-net1,ip=192.0.2.42 --network=name=my-net2,ip=192.0.3.42 busybox
```

sysctl settings that start with net.ipv4., net.ipv6. or net.mpls. can be
set per-interface using driver-opt label com.docker.network.endpoint.sysctls.
The interface name must be the string IFNAME.

To set more than one sysctl for an interface, quote the whole driver-opt field,
remembering to escape the quotes for the shell if necessary. For example, if the
interface to my-net is given name eth0, the following example sets sysctls
net.ipv4.conf.eth0.log_martians=1 and net.ipv4.conf.eth0.forwarding=0, and
assigns the IPv4 address 192.0.2.42.

```console
$ docker network create --subnet 192.0.2.0/24 my-net
$ docker run -itd --network=name=my-net,\"driver-opt=com.docker.network.endpoint.sysctls=net.ipv4.conf.IFNAME.log_martians=1,net.ipv4.conf.IFNAME.forwarding=0\",ip=192.0.2.42 busybox
```

> Note
>
> Network drivers may restrict the sysctl settings that can be modified and, to protect
> the operation of the network, new restrictions may be added in the future.

For more information on connecting a container to a network when using the run command,
see the
Docker network overview.
