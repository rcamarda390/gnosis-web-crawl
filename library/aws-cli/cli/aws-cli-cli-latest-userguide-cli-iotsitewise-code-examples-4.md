---
title: "AWS IoT SiteWise examples using AWS CLI: create-asset"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: create-asset."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-5.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: create-asset.

## create-asset

<a name="iotsitewise_CreateAsset_cli_topic"></a>

The following code example shows how to use create-asset.

AWS CLI
To create an asset
The following create-asset example creates a wind turbine asset from a wind turbine asset model.

```
aws iotsitewise create-asset \
    --asset-model-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --asset-name {{"Wind Turbine 1"}}
```
Output:

```
{
    "assetId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "assetArn": "arn:aws:iotsitewise:us-west-2:123456789012:asset/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "assetStatus": {
        "state": "CREATING"
    }
}
```
For more information, see [Creating assets](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/create-assets.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [CreateAsset](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/create-asset.html) in *AWS CLI Command Reference*.

## create-dashboard

<a name="iotsitewise_CreateDashboard_cli_topic"></a>

The following code example shows how to use create-dashboard.

AWS CLI
To create a dashboard
The following create-dashboard example creates a dashboard with a line chart that displays total generated power for a wind farm.

```
aws iotsitewise create-dashboard \
    --project-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --dashboard-name {{"Wind Farm"}} \
    --dashboard-definition {{file://create-wind-farm-dashboard.json}}
```
Contents of create-wind-farm-dashboard.json:

```
{
    "widgets": [
        {
            "type": "monitor-line-chart",
            "title": "Generated Power",
            "x": 0,
            "y": 0,
            "height": 3,
            "width": 3,
            "metrics": [
                {
                    "label": "Power",
                    "type": "iotsitewise",
                    "assetId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
                    "propertyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
                }
            ]
        }
    ]
}
```
Output:

```
{
    "dashboardId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
    "dashboardArn": "arn:aws:iotsitewise:us-west-2:123456789012:dashboard/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444"
}
```
For more information, see [Creating dashboards (CLI)](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/create-dashboards-using-aws-cli.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [CreateDashboard](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/create-dashboard.html) in *AWS CLI Command Reference*.

## create-gateway

<a name="iotsitewise_CreateGateway_cli_topic"></a>

The following code example shows how to use create-gateway.

AWS CLI
To create a gateway
The following create-gateway example creates a gateway that runs on AWS IoT Greengrass.

```
aws iotsitewise create-gateway \
    --gateway-name {{ExampleCorpGateway}} \
    --gateway-platform {{greengrass={groupArn=arn:aws:greengrass:us-west-2:123456789012:/greengrass/groups/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}}
```
Output:

```
{
    "gatewayId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "gatewayArn": "arn:aws:iotsitewise:us-west-2:123456789012:gateway/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Configuring a gateway](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/configure-gateway.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [CreateGateway](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/create-gateway.html) in *AWS CLI Command Reference*.
