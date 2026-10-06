---
title: "Clustering: Setup Examples"
category: enterprise
audience: agent
tags: ["bifrost"]
source_url: https://docs.getbifrost.ai/enterprise/clustering.md
last_reviewed: 2026-10-06
verified_against: "docs.getbifrost.ai snapshot 2026-10-06"
task: "Use Clustering: Setup Examples."
relates_to: ["bifrost-enterprise-clustering", "bifrost-enterprise-clustering-11", "bifrost-enterprise-clustering-13"]
---

# Clustering

> Source: https://docs.getbifrost.ai/enterprise/clustering.md · Verified against: docs.getbifrost.ai snapshot 2026-10-06 · Last reviewed: 2026-10-06 · Task: Use Clustering: Setup Examples.

## Setup Examples

<Tabs>
  <Tab title="Cloud DNS (AWS Route53)">
    ```bash theme={null}
    # Create A records for each node
    aws route53 change-resource-record-sets \
      --hosted-zone-id Z1234567890ABC \
      --change-batch '{
        "Changes": [{
          "Action": "CREATE",
          "ResourceRecordSet": {
            "Name": "bifrost-cluster.internal.company.com",
            "Type": "A",
            "TTL": 60,
            "ResourceRecords": [
              {"Value": "10.0.1.10"},
              {"Value": "10.0.1.11"},
              {"Value": "10.0.1.12"}
            ]
          }
        }]
      }'
    ```
  </Tab>

  <Tab title="Kubernetes Headless Service">
    ```yaml theme={null}
    apiVersion: v1
    kind: Service
    metadata:
      name: bifrost-cluster
      namespace: default
    spec:
      clusterIP: None  # Headless service
      selector:
        app: bifrost
      ports:
      - port: 10101
        name: gossip
    ---
    # DNS will resolve bifrost-cluster.default.svc.cluster.local
    # to all pod IPs matching the selector
    ```
  </Tab>

  <Tab title="Local DNS (dnsmasq)">
    ```bash theme={null}
    # /etc/dnsmasq.conf
    address=/bifrost-cluster.local/192.168.1.10
    address=/bifrost-cluster.local/192.168.1.11
    address=/bifrost-cluster.local/192.168.1.12

    # Or use /etc/hosts on each node
    echo "192.168.1.10 node1.bifrost.local" >> /etc/hosts
    echo "192.168.1.11 node2.bifrost.local" >> /etc/hosts
    echo "192.168.1.12 node3.bifrost.local" >> /etc/hosts
    ```
  </Tab>
</Tabs>

## Troubleshooting

<Accordion title="DNS lookup errors">
  **Symptoms**: "dns lookup error" in logs, no nodes discovered

  **Solutions**:

  * Verify DNS names are resolvable: `nslookup bifrost-cluster.local`
  * Check DNS server is accessible from Bifrost nodes
  * Verify `/etc/resolv.conf` has correct nameserver
  * Test DNS resolution from inside container if using Docker
  * Check for DNS caching issues (try flushing DNS cache)
</Accordion>

<Accordion title="No nodes discovered via DNS">
  **Symptoms**: DNS resolves but cluster has 0 members

  **Solutions**:

  * Verify DNS returns multiple A records (not CNAME)
  * Check that returned IPs are correct and reachable
  * Ensure `bind_port` matches actual gossip port on nodes
  * Verify nodes are listening on returned IP addresses
  * Use `dig` or `nslookup` to verify DNS response format
</Accordion>

<Accordion title="Nodes discovered but can't connect">
  **Symptoms**: IPs discovered but gossip connection fails

  **Solutions**:

  * Verify gossip port (10101) and gRPC port (10102) are open on all nodes
  * Check firewall rules between nodes
  * Ensure nodes are listening on correct network interface
  * Verify IP addresses match node's actual network addresses
  * Test connectivity: `telnet <ip> 10101`
</Accordion>

***

## UDP Broadcast Discovery

**Best for:** Local network deployments, on-premise infrastructure, development clusters

UDP broadcast discovery automatically finds nodes on the same local network using broadcast packets. No external dependencies required.

## How It Works

1. Nodes broadcast UDP discovery beacons on configured port
2. Other nodes on the same network respond with acknowledgments
3. Nodes discover each other's IP addresses automatically
4. Limited to nodes on the same broadcast domain (subnet)
5. Requires `allowed_address_space` for security

## Configuration

```json theme={null}
{
  "cluster_config": {
    "enabled": true,
    "discovery": {
      "enabled": true,
      "type": "udp",
      "service_name": "bifrost-cluster",
      "udp_broadcast_port": 9999,
      "allowed_address_space": [
        "192.168.1.0/24",
        "10.0.0.0/8"
      ],
      "dial_timeout": "10s"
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
