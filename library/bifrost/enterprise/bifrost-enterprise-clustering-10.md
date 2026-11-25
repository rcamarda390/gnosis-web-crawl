---
title: "Clustering: Troubleshooting"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-11-25
verified_against: "docs.getbifrost.ai snapshot 2026-11-25"
task: "Use Clustering: Troubleshooting."
relates_to:
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-9.md
  - by-subject/bifrost/enterprise/bifrost-enterprise-clustering-11.md
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Clustering: Troubleshooting.

## Troubleshooting

> [accordion] Failed to create etcd client
>
> Symptoms: "etcd client error" on startup
>
> Solutions:
>
> * Verify etcd endpoints are accessible
> * Check URL format (http\:// or https\://)
> * Ensure etcd cluster is healthy and running
> * Verify network connectivity to etcd endpoints
> * Check firewall rules allow connections to port 2379
> * Increase dial_timeout if network is slow

> [accordion] Failed to register with etcd
>
> Symptoms: "failed to register with etcd" errors
>
> Solutions:
>
> * Verify etcd cluster is accepting writes
> * Check etcd cluster has available space
> * Ensure authentication credentials if etcd has auth enabled
> * Review etcd logs for permission or quota errors
> * Verify node can resolve etcd hostnames

> [accordion] Lease keepalive failures
>
> Symptoms: Nodes repeatedly registering/deregistering
>
> Solutions:
>
> * Check network stability between nodes and etcd
> * Verify etcd cluster is not overloaded
> * Monitor etcd metrics for high latency
> * Increase lease TTL if network has high latency
> * Check for etcd leader election issues

## DNS Discovery

Best for: Traditional infrastructure, static node addresses, cloud DNS services

DNS discovery uses standard DNS resolution to discover cluster nodes. Works with any DNS server and is ideal for static deployments or cloud environments with DNS integration.

## How It Works

1. Configure DNS A records or SRV records for cluster nodes
2. Bifrost queries DNS to resolve configured names
3. All returned IP addresses are treated as potential cluster members
4. Supports multiple DNS names for different node groups
5. Works with internal DNS, cloud DNS, or public DNS

## Configuration

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "dns",
      "service_name": "bifrost-cluster",
      "dns_names": [
        "bifrost-cluster.local",
        "bifrost-nodes.internal.company.com"
      ],
      "bind_port": 10101
    },
    "gossip": {
      "port": 10101,
      "config": {
        "timeout_seconds": 10,
        "success_threshold": 3,
        "failure_threshold": 3
      }
    }
  }
}
```

## Configuration Parameters

| Parameter | Required | Description | Example |
| - | - | - | - |
| dns_names | Yes | Array of DNS names to resolve | ["bifrost.local"], ["node1.local", "node2.local", "node3.local"] |
| bind_port | No | Port appended to discovered IPs | 10101 (default) |

> [!TIP]
>
> DNS discovery is passive - it doesn't register nodes. You must manage DNS records externally (via DNS server, cloud DNS, or Kubernetes DNS).

## Setup Examples

> [tab] Cloud DNS (AWS Route53)
>
> ```bash theme={null}
> # Create A records for each node
> aws route53 change-resource-record-sets \
>   --hosted-zone-id Z1234567890ABC \
>   --change-batch '{
>     "Changes": [{
>       "Action": "CREATE",
>       "ResourceRecordSet": {
>         "Name": "bifrost-cluster.internal.company.com",
>         "Type": "A",
>         "TTL": 60,
>         "ResourceRecords": [
>           {"Value": "10.0.1.10"},
>           {"Value": "10.0.1.11"},
>           {"Value": "10.0.1.12"}
>         ]
>       }
>     }]
>   }'
> ```

> [tab] Kubernetes Headless Service
>
> ```yaml theme={null}
> apiVersion: v1
> kind: Service
> metadata:
>   name: bifrost-cluster
>   namespace: default
> spec:
>   clusterIP: None  # Headless service
>   selector:
>     app: bifrost
>   ports:
>   - port: 10101
>     name: gossip
> ---
> # DNS will resolve bifrost-cluster.default.svc.cluster.local
> # to all pod IPs matching the selector
> ```

> [tab] Local DNS (dnsmasq)
>
> ```bash theme={null}
> # /etc/dnsmasq.conf
> address=/bifrost-cluster.local/192.168.1.10
> address=/bifrost-cluster.local/192.168.1.11
> address=/bifrost-cluster.local/192.168.1.12
>
> # Or use /etc/hosts on each node
> echo "192.168.1.10 node1.bifrost.local" >> /etc/hosts
> echo "192.168.1.11 node2.bifrost.local" >> /etc/hosts
> echo "192.168.1.12 node3.bifrost.local" >> /etc/hosts
> ```
