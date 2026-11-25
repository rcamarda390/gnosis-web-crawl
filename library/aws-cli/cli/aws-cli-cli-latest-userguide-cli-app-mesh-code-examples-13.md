---
title: "App Mesh examples using AWS CLI: list-virtual-nodes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use App Mesh examples using AWS CLI: list-virtual-nodes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples-12.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples-14.md
---

# App Mesh examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use App Mesh examples using AWS CLI: list-virtual-nodes.

## list-virtual-nodes

<a name="app-mesh_ListVirtualNodes_cli_topic"></a>

The following code example shows how to use list-virtual-nodes.

AWS CLI
To list virtual nodes
The following list-virtual-nodes example lists all of the virtual nodes in the specified service mesh.

```
aws appmesh list-virtual-nodes \
    --mesh-name {{app1}}
```
Output:

```
{
    "virtualNodes": [
        {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1/virtualNode/vnServiceBv1",
            "meshName": "app1",
            "virtualNodeName": "vnServiceBv1"
        },
        {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1/virtualNode/vnServiceBv2",
            "meshName": "app1",
            "virtualNodeName": "vnServiceBv2"
        }
    ]
}
```
For more information, see [Virtual Nodes](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_nodes.html) in the *AWS App Mesh User Guide*.
+  For API details, see [ListVirtualNodes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/list-virtual-nodes.html) in *AWS CLI Command Reference*.

## list-virtual-routers

<a name="app-mesh_ListVirtualRouters_cli_topic"></a>

The following code example shows how to use list-virtual-routers.

AWS CLI
To list virtual routers
The following list-virtual-routers example lists all of the virtual routers in the specified service mesh.

```
aws appmesh list-virtual-routers \
    --mesh-name {{app1}}
```
Output:

```
{
    "virtualRouters": [
        {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1/virtualRouter/vrServiceB",
            "meshName": "app1",
            "virtualRouterName": "vrServiceB"
        }
    ]
}
```
For more information, see [Virtual Routers](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_routers.html) in the *AWS App Mesh User Guide*.
+  For API details, see [ListVirtualRouters](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/list-virtual-routers.html) in *AWS CLI Command Reference*.

## list-virtual-services

<a name="app-mesh_ListVirtualServices_cli_topic"></a>

The following code example shows how to use list-virtual-services.

AWS CLI
To list virtual services
The following list-virtual-services example lists all of the virtual services in the specified service mesh.

```
aws appmesh list-virtual-services \
    --mesh-name {{app1}}
```
Output:

```
{
    "virtualServices": [
        {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1/virtualService/serviceA.svc.cluster.local",
            "meshName": "app1",
            "virtualServiceName": "serviceA.svc.cluster.local"
        },
        {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1/virtualService/serviceB.svc.cluster.local",
            "meshName": "app1",
            "virtualServiceName": "serviceB.svc.cluster.local"
        }
    ]
}
```
For more information, see [Virtual Services](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_services.html) in the *AWS App Mesh User Guide*.
+  For API details, see [ListVirtualServices](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/list-virtual-services.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="app-mesh_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a resource
The following tag-resource example adds the tag key1 with the value value1 to the specified resource.

```
aws appmesh tag-resource \
    --resource-arn {{arn:aws:appmesh:us-west-2:123456789012:mesh/app1}} \
    --tags {{key=key1,value=value1}}
```
This command produces no output.
For more information, see [Service Meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/meshes.html) in the *AWS App Mesh User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/tag-resource.html) in *AWS CLI Command Reference*.
