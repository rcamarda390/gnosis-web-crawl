---
title: "Cluster: cluster_config.broker"
category: deployment-guides
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/deployment-guides/config-json/cluster.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Cluster: cluster_config.broker."
relates_to:
  - by-subject/bifrost/deployment-guides/bifrost-deployment-guides-config-json-cluster.md
---

# Cluster

> Source: https://docs.getbifrost.ai/deployment-guides/config-json/cluster.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Cluster: cluster_config.broker.

## cluster_config.broker

| Field | Type | Description |
| - | - | - |
| address | string | host:port of the broker that nodes dial (required in broker mode) |
| tls | boolean | Dial the broker over TLS (set true for HTTPS endpoints like Cloud Run) |
| auth_token | string | Optional shared secret sent on connect; the broker rejects nodes without it when set |
| listen_port | integer | Port the broker process serves on, used only by -mode=broker (default 50051) |

## cluster_config.gossip

| Field | Type | Description |
| - | - | - |
| port | integer | Gossip port for this node |
| config.timeout_seconds | integer | Liveness timeout |
| config.success_threshold | integer | Success count before healthy |
| config.failure_threshold | integer | Failure count before unhealthy |

## cluster_config.discovery

| Field | Type | Description |
| - | - | - |
| enabled | boolean | Enables discovery process |
| type | string | kubernetes, dns, udp, consul, etcd, mdns |
| service_name | string | Service identifier (required for consul, etcd, udp, typically mdns; optional for kubernetes and dns) |
| bind_port | integer | Port appended to discovered hosts if missing |
| dial_timeout | string | Go duration string ("5s", "30s", "1m") |
| allowed_address_space | array of strings | CIDR filters for discovered nodes |
| k8s_namespace | string | Kubernetes namespace for pod discovery |
| k8s_label_selector | string | Kubernetes label selector |
| dns_names | array of strings | DNS names to resolve |
| udp_broadcast_port | integer | UDP broadcast port (required for udp) |
| consul_address | string | Consul agent address (default: localhost:8500) |
| etcd_endpoints | array of strings | etcd endpoint URLs |
| mdns_service | string | Optional mDNS service type override (e.g. "_bifrost-cluster._tcp") |

> [!NOTE]
>
> For discovery.type: "mdns", service_name is sufficient for most setups. When mdns_service is omitted, Bifrost derives the mDNS service type as "_<service_name>._tcp". If you set mdns_service, it overrides the derived value and is used for both mDNS registration and browsing.

> [!WARNING]
>
> For discovery.type: "udp", configure both udp_broadcast_port and allowed_address_space.

> [!NOTE]
>
> consul_address is the only Consul field in config.json. ACL tokens, TLS, namespace, and datacenter are not config.json fields - set them with Consul's standard environment variables on the Bifrost process instead. See [Consul Discovery → Authentication and TLS](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md) for the full list.

For discovery-method deep dives and deployment patterns, see [Enterprise Clustering](by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md).
