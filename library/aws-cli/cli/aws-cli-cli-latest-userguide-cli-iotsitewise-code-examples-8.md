---
title: "AWS IoT SiteWise examples using AWS CLI: describe-asset-property"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: describe-asset-property."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-9.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: describe-asset-property.

## describe-asset-property

<a name="iotsitewise_DescribeAssetProperty_cli_topic"></a>

The following code example shows how to use describe-asset-property.

AWS CLI
To describe an asset property
The following describe-asset-property example describes a wind farm asset's total generated power property.

```
aws iotsitewise describe-asset-property \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --property-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

## describe-asset-property (cont. 1)

```
{
    "assetId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "assetName": "Wind Farm 1",
    "assetModelId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
    "assetProperty": {
        "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "name": "Total Generated Power",
        "notification": {
            "topic": "$aws/sitewise/asset-models/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333/assets/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111/properties/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "state": "DISABLED"
        },
        "dataType": "DOUBLE",
        "unit": "kW",
        "type": {
            "metric": {
                "expression": "sum(power)",
                "variables": [
                    {
                        "name": "power",
                        "value": {
                            "propertyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
                            "hierarchyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555"
                        }
                    }
                ],
                "window": {
                    "tumbling": {
                        "interval": "1h"
                    }
                }
            }
        }
    }
}
```
For more information, see [Model industrial assets](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/industrial-asset-models.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [DescribeAssetProperty](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/describe-asset-property.html) in *AWS CLI Command Reference*.

## describe-asset

<a name="iotsitewise_DescribeAsset_cli_topic"></a>

The following code example shows how to use describe-asset.

AWS CLI
To describe an asset
The following describe-asset example describes a wind farm asset.

```
aws iotsitewise describe-asset \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "assetId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "assetArn": "arn:aws:iotsitewise:us-west-2:123456789012:asset/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "assetName": "Wind Farm 1",
    "assetModelId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "assetProperties": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "name": "Region",
            "dataType": "STRING"
        },
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "name": "Total Generated Power",
            "dataType": "DOUBLE",
            "unit": "kW"
        }
    ],
    "assetHierarchies": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE55555",
            "name": "Wind Turbines"
        }
    ],
    "assetCreationDate": 1575672453.0,
    "assetLastUpdateDate": 1575672453.0,
    "assetStatus": {
        "state": "ACTIVE"
    }
}
```
For more information, see [Check the status of an asset](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/check-asset-status.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [DescribeAsset](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/describe-asset.html) in *AWS CLI Command Reference*.
