---
title: "AWS IoT SiteWise examples using AWS CLI: delete-asset"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: delete-asset."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-7.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: delete-asset.

## delete-asset

<a name="iotsitewise_DeleteAsset_cli_topic"></a>

The following code example shows how to use delete-asset.

AWS CLI
To delete an asset
The following delete-asset example deletes a wind turbine asset.

```
aws iotsitewise delete-asset \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "assetStatus": {
        "state": "DELETING"
    }
}
```
For more information, see [Deleting assets](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/delete-assets.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [DeleteAsset](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/delete-asset.html) in *AWS CLI Command Reference*.

## delete-dashboard

<a name="iotsitewise_DeleteDashboard_cli_topic"></a>

The following code example shows how to use delete-dashboard.

AWS CLI
To delete a dashboard
The following delete-dashboard example deletes a wind turbine dashboard.

```
aws iotsitewise delete-dashboard \
    --dashboard-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Deleting dashboards](https://docs.aws.amazon.com/iot-sitewise/latest/appguide/delete-dashboards.html) in the *AWS IoT SiteWise Monitor Application Guide*.
+  For API details, see [DeleteDashboard](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/delete-dashboard.html) in *AWS CLI Command Reference*.

## delete-gateway

<a name="iotsitewise_DeleteGateway_cli_topic"></a>

The following code example shows how to use delete-gateway.

AWS CLI
To delete a gateway
The following delete-gateway example deletes a gateway.

```
aws iotsitewise delete-gateway \
    --gateway-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Ingesting data using a gateway](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/gateways.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [DeleteGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/delete-gateway.html) in *AWS CLI Command Reference*.

## delete-portal

<a name="iotsitewise_DeletePortal_cli_topic"></a>

The following code example shows how to use delete-portal.

AWS CLI
To delete a portal
The following delete-portal example deletes a web portal for a wind farm company.

```
aws iotsitewise delete-portal \
    --portal-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "portalStatus": {
        "state": "DELETING"
    }
}
```
For more information, see [Deleting a portal](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/portal-delete-portal.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [DeletePortal](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/delete-portal.html) in *AWS CLI Command Reference*.

## delete-project

<a name="iotsitewise_DeleteProject_cli_topic"></a>

The following code example shows how to use delete-project.

AWS CLI
To delete a project
The following delete-project example deletes a wind farm project.

```
aws iotsitewise delete-project \
    --project-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Deleting projects](https://docs.aws.amazon.com/iot-sitewise/latest/appguide/delete-projects.html) in the *AWS IoT SiteWise Monitor Application Guide*.
+  For API details, see [DeleteProject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/delete-project.html) in *AWS CLI Command Reference*.
