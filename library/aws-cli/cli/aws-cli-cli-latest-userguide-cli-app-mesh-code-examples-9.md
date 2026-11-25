---
title: "App Mesh examples using AWS CLI: delete-virtual-node"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use App Mesh examples using AWS CLI: delete-virtual-node."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples-10.md
---

# App Mesh examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use App Mesh examples using AWS CLI: delete-virtual-node.

## delete-virtual-node

<a name="app-mesh_DeleteVirtualNode_cli_topic"></a>

The following code example shows how to use delete-virtual-node.

AWS CLI
To delete a virtual node
The following delete-virtual-node example deletes the specified virtual node.

```
aws appmesh delete-virtual-node \
    --mesh-name {{app1}} \
    --virtual-node-name {{vnServiceBv2}}
```
Output:

```
{
    "virtualNode": {
        "meshName": "app1",
        "metadata": {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1/virtualNode/vnServiceBv2",
            "createdAt": 1563810117.297,
            "lastUpdatedAt": 1563824700.678,
            "uid": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "version": 2
        },
        "spec": {
            "backends": [],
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
                    "hostname": "serviceBv2.svc.cluster.local"
                }
            }
        },
        "status": {
            "status": "DELETED"
        },
        "virtualNodeName": "vnServiceBv2"
    }
}
```
For more information, see [Virtual Nodes](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_nodes.html) in the *AWS App Mesh User Guide*.
+  For API details, see [DeleteVirtualNode](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/delete-virtual-node.html) in *AWS CLI Command Reference*.

## delete-virtual-router

<a name="app-mesh_DeleteVirtualRouter_cli_topic"></a>

The following code example shows how to use delete-virtual-router.

AWS CLI
To delete a virtual router
The following delete-virtual-router example deletes the specified virtual router.

```
aws appmesh delete-virtual-router \
    --mesh-name {{app1}} \
    --virtual-router-name {{vrServiceB}}
```
Output:

```
{
    "virtualRouter": {
        "meshName": "app1",
        "metadata": {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1/virtualRouter/vrServiceB",
            "createdAt": 1563810546.59,
            "lastUpdatedAt": 1563824253.467,
            "uid": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "version": 3
        },
        "spec": {
            "listeners": [
                {
                    "portMapping": {
                        "port": 80,
                        "protocol": "http"
                    }
                }
            ]
        },
        "status": {
            "status": "DELETED"
        },
        "virtualRouterName": "vrServiceB"
    }
}
```
For more information, see [Virtual Routers](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_routers.html) in the *AWS App Mesh User Guide*.
+  For API details, see [DeleteVirtualRouter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/delete-virtual-router.html) in *AWS CLI Command Reference*.
