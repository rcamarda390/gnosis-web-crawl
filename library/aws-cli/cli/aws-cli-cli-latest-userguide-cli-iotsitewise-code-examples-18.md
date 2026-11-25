---
title: "AWS IoT SiteWise examples using AWS CLI: update-asset-property"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: update-asset-property."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-19.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: update-asset-property.

## update-asset-property

<a name="iotsitewise_UpdateAssetProperty_cli_topic"></a>

The following code example shows how to use update-asset-property.

AWS CLI
Example 1: To update an asset property's alias
The following update-asset-property example updates a wind turbine asset's power property alias.

```
aws iotsitewise update-asset-property \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --property-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE55555}} \
    --property-alias {{"/examplecorp/windfarm/1/turbine/1/power"}} \
    --property-notification-state {{DISABLED}}
```
This command produces no output.
For more information, see [Update an asset property alias](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/update-data-streams-method.html) in the *AWS IoT SiteWise User Guide*.
Example 2: To enable asset property notifications
The following update-asset-property example enables asset property update notifications for a wind turbine asset's power property. Property value updates are published to the MQTT topic $aws/sitewise/asset-models/<assetModelId>/assets/<assetId>/properties/<propertyId>, where each ID is replaced by the property, asset, and model ID of the asset property.

```
aws iotsitewise update-asset-property \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --property-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE66666}} \
    --property-notification-state {{ENABLED}} \
    --property-alias {{"/examplecorp/windfarm/1/turbine/1/power"}}
```
This command produces no output.
For more information, see [Interacting with other services](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/interact-with-other-services.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [UpdateAssetProperty](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/update-asset-property.html) in *AWS CLI Command Reference*.

## update-asset

<a name="iotsitewise_UpdateAsset_cli_topic"></a>

The following code example shows how to use update-asset.

AWS CLI
To update an asset's name
The following update-asset example updates a wind turbine asset's name.

```
aws iotsitewise update-asset \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --asset-name {{"Wind Turbine 2"}}
```
Output:

```
{
    "assetStatus": {
        "state": "UPDATING"
    }
}
```
For more information, see [Updating assets](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/update-assets.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [UpdateAsset](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/update-asset.html) in *AWS CLI Command Reference*.

## update-dashboard

<a name="iotsitewise_UpdateDashboard_cli_topic"></a>

The following code example shows how to use update-dashboard.

AWS CLI
To update a dashboard
The following update-dashboard example changes the title of a dashboard's line chart that displays total generated power for a wind farm.

```
aws iotsitewise update-dashboard \
    --dashboard-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --dashboard-name {{"Wind Farm"}} \
    --dashboard-definition {{file://update-wind-farm-dashboard.json}}
```
Contents of update-wind-farm-dashboard.json:

```
{
    "widgets": [
        {
            "type": "monitor-line-chart",
            "title": "Total Generated Power",
            "x": 0,
            "y": 0,
            "height": 3,
            "width": 3,
            "metrics": [
                {
                    "label": "Power",
                    "type": "iotsitewise",
                    "assetId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
                    "propertyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE99999"
                }
            ]
        }
    ]
}
```
This command produces no output.
For more information, see [Creating dashboards (CLI)](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/create-dashboards-using-aws-cli.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [UpdateDashboard](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/update-dashboard.html) in *AWS CLI Command Reference*.
