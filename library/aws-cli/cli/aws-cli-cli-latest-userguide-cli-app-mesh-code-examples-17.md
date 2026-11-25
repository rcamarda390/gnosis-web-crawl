---
title: "App Mesh examples using AWS CLI: update-virtual-service"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use App Mesh examples using AWS CLI: update-virtual-service."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-app-mesh-code-examples-16.md
---

# App Mesh examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_app-mesh_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use App Mesh examples using AWS CLI: update-virtual-service.

## update-virtual-service

<a name="app-mesh_UpdateVirtualService_cli_topic"></a>

The following code example shows how to use update-virtual-service.

AWS CLI
To update a virtual service
The following update-virtual-service example uses a JSON input file to update a virtual service to use a virtual router provider.

```
aws appmesh update-virtual-service \
    --cli-input-json {{file://update-virtual-service.json}}
```
Contents of update-virtual-service.json:

```
{
    "meshName": "app1",
    "spec": {
        "provider": {
            "virtualRouter": {
                "virtualRouterName": "vrServiceA"
            }
        }
    },
    "virtualServiceName": "serviceA.svc.cluster.local"
}
```
Output:

```
{
    "virtualService": {
        "meshName": "app1",
        "metadata": {
            "arn": "arn:aws:appmesh:us-west-2:123456789012:mesh/app1/virtualService/serviceA.svc.cluster.local",
            "createdAt": 1563810859.474,
            "lastUpdatedAt": 1563820257.411,
            "uid": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "version": 3
        },
        "spec": {
            "provider": {
                "virtualRouter": {
                    "virtualRouterName": "vrServiceA"
                }
            }
        },
        "status": {
            "status": "ACTIVE"
        },
        "virtualServiceName": "serviceA.svc.cluster.local"
    }
}
```
For more information, see [Virtual Services](https://docs.aws.amazon.com/app-mesh/latest/userguide/virtual_services.html) in the *AWS App Mesh User Guide*.
+  For API details, see [UpdateVirtualService](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/appmesh/update-virtual-service.html) in *AWS CLI Command Reference*.
