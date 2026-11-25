---
title: "App Mesh examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use App Mesh examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples-15.md
---

# App Mesh examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use App Mesh examples using AWS CLI: untag-resource.

## untag-resource

<a name="app-mesh_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To untag a resource
The following untag-resource example removes a tag with the key key1 from the specified resource.

```
aws appmesh untag-resource \
    --resource-arn {{arn:aws:appmesh:us-west-2:123456789012:mesh/app1}} \
    --tag-keys {{key1}}
```
This command produces no output.
For more information, see [Service Meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/meshes.html) in the *AWS App Mesh User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/untag-resource.html) in *AWS CLI Command Reference*.

## update-mesh

<a name="app-mesh_UpdateMesh_cli_topic"></a>

The following code example shows how to use update-mesh.

AWS CLI
To update a service mesh
The following update-mesh example uses a JSON input file to update a service mesh to allow all external egress traffic to be forwarded through the Envoy proxy untouched.

```
aws appmesh update-mesh \
    --cli-input-json {{file://update-mesh.json}}
```
Contents of update-mesh.json:

```
{
    "meshName": "app1",
    "spec": {
        "egressFilter": {
            "type": "ALLOW_ALL"
        }
    }
}
```
Output:

```
{
    "mesh": {
        "meshName": "app1",
        "metadata": {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1",
            "createdAt": 1563809909.282,
            "lastUpdatedAt": 1563812829.687,
            "uid": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "version": 2
        },
        "spec": {
            "egressFilter": {
                "type": "ALLOW_ALL"
            }
        },
        "status": {
            "status": "ACTIVE"
        }
    }
}
```
For more information, see [Service Meshes](https://docs.aws.amazon.com/app-mesh/latest/userguide/meshes.html) in the *AWS App Mesh User Guide*.
+  For API details, see [UpdateMesh](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/update-mesh.html) in *AWS CLI Command Reference*.

## update-route

<a name="app-mesh_UpdateRoute_cli_topic"></a>

The following code example shows how to use update-route.

AWS CLI
To update a route
The following update-route example uses a JSON input file to update the weights for a route.

```
aws appmesh update-route \
    --cli-input-json {{file://update-route-weighted.json}}
```
Contents of update-route-weighted.json:

```
{
    "meshName": "app1",
    "routeName": "toVnServiceB-weighted",
    "spec": {
        "httpRoute": {
            "action": {
                "weightedTargets": [
                    {
                        "virtualNode": "vnServiceBv1",
                        "weight": 80
                    },
                    {
                        "virtualNode": "vnServiceBv2",
                        "weight": 20
                    }
                ]
            },
            "match": {
                "prefix": "/"
            }
        }
    },
    "virtualRouterName": "vrServiceB"
}
```
Output:
