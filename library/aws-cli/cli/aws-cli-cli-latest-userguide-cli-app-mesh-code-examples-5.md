---
title: "App Mesh examples using AWS CLI: create-virtual-gateway"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use App Mesh examples using AWS CLI: create-virtual-gateway."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples-6.md
---

# App Mesh examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use App Mesh examples using AWS CLI: create-virtual-gateway.

## create-virtual-gateway

<a name="app-mesh_CreateVirtualGateway_cli_topic"></a>

The following code example shows how to use create-virtual-gateway.

AWS CLI
To create a new virtual gateway
The following create-virtual-gateway example uses a JSON input file to create a virtual gateway with a listener for HTTP using port 9080.

```
aws appmesh create-virtual-gateway \
    --mesh-name {{meshName}} \
    --virtual-gateway-name {{virtualGatewayName}} \
    --cli-input-json {{file://create-virtual-gateway.json}}
```
Contents of create-virtual-gateway.json:

```
{
    "spec": {
        "listeners": [
            {
                "portMapping": {
                    "port": 9080,
                    "protocol": "http"
                }
            }
        ]
    }
}
```
Output:

```
{
    "virtualGateway": {
        "meshName": "meshName",
        "metadata": {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/meshName/virtualGateway/virtualGatewayName",
            "createdAt": "2022-04-06T10:42:42.015000-05:00",
            "lastUpdatedAt": "2022-04-06T10:42:42.015000-05:00",
            "meshOwner": "123456789012",
            "resourceOwner": "123456789012",
            "uid": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "version": 1
        },
        "spec": {
            "listeners": [
                {
                    "portMapping": {
                        "port": 9080,
                        "protocol": "http"
                    }
                }
            ]
        },
        "status": {
            "status": "ACTIVE"
        },
        "virtualGatewayName": "virtualGatewayName"
    }
}
```
For more information, see [Virtual Gateways](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_gateways.html) in the *AWS App Mesh User Guide*.
+  For API details, see [CreateVirtualGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/create-virtual-gateway.html) in *AWS CLI Command Reference*.

## create-virtual-node

<a name="app-mesh_CreateVirtualNode_cli_topic"></a>

The following code example shows how to use create-virtual-node.

AWS CLI
Example 1: To create a new virtual node that uses DNS for discovery
The following create-virtual-node example uses a JSON input file to create a virtual node that uses DNS for service discovery.

```
aws appmesh create-virtual-node \
    --cli-input-json {{file://create-virtual-node-dns.json}}
```
Contents of create-virtual-node-dns.json:

```
{
    "meshName": "app1",
    "spec": {
        "listeners": [
            {
                "portMapping": {
                    "port": 80,
                    "protocol": "http"
                }
            }
        ],
        "serviceDiscovery": {
            "dns": {
                "hostname": "serviceBv1.svc.cluster.local"
            }
        }
    },
    "virtualNodeName": "vnServiceBv1"
}
```
Output:

```
{
    "virtualNode": {
        "meshName": "app1",
        "metadata": {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1/virtualNode/vnServiceBv1",
            "createdAt": 1563810019.874,
            "lastUpdatedAt": 1563810019.874,
            "uid": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "version": 1
        },
        "spec": {
            "listeners": [
                {
                    "portMapping": {
                        "port": 80,
                        "protocol": "http"
                    }
                }
            ],
            "serviceDiscovery": {
                "dns": {
                    "hostname": "serviceBv1.svc.cluster.local"
                }
            }
        },
        "status": {
            "status": "ACTIVE"
        },
        "virtualNodeName": "vnServiceBv1"
    }
}
```
Example 2: To create a new virtual node that uses AWS Cloud Map for discovery
The following create-virtual-node example uses a JSON input file to create a virtual node that uses AWS Cloud Map for service discovery.
