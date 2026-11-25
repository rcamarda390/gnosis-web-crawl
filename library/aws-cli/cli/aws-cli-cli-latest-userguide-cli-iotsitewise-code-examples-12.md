---
title: "AWS IoT SiteWise examples using AWS CLI: get-asset-property-value-history (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: get-asset-property-value-history (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-13.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: get-asset-property-value-history (cont. 1).

## get-asset-property-value-history (cont. 1)

```
{
    "assetPropertyValueHistory": [
        {
            "value": {
                "doubleValue": 7217.787046814844
            },
            "timestamp": {
                "timeInSeconds": 1580852100,
                "offsetInNanos": 0
            },
            "quality": "GOOD"
        },
        {
            "value": {
                "doubleValue": 6941.242811875451
            },
            "timestamp": {
                "timeInSeconds": 1580852400,
                "offsetInNanos": 0
            },
            "quality": "GOOD"
        },
        {
            "value": {
                "doubleValue": 6976.797662266717
            },
            "timestamp": {
                "timeInSeconds": 1580852700,
                "offsetInNanos": 0
            },
            "quality": "GOOD"
        },
        {
            "value": {
                "doubleValue": 6890.8677520453875
            },
            "timestamp": {
                "timeInSeconds": 1580853000,
                "offsetInNanos": 0
            },
            "quality": "GOOD"
        }
    ]
}
```
For more information, see [Querying historical asset property values](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/historical-values.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [GetAssetPropertyValueHistory](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/get-asset-property-value-history.html) in *AWS CLI Command Reference*.

## get-asset-property-value

<a name="iotsitewise_GetAssetPropertyValue_cli_topic"></a>

The following code example shows how to use get-asset-property-value.

AWS CLI
To retrieve an asset property's current value
The following get-asset-property-value example retrieves a wind turbine asset's current total power.

```
aws iotsitewise get-asset-property-value \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --property-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE66666}}
```
Output:

```
{
    "propertyValue": {
        "value": {
            "doubleValue": 6890.8677520453875
        },
        "timestamp": {
            "timeInSeconds": 1580853000,
            "offsetInNanos": 0
        },
        "quality": "GOOD"
    }
}
```
For more information, see [Querying current asset property values](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/current-values.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [GetAssetPropertyValue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/get-asset-property-value.html) in *AWS CLI Command Reference*.

## list-access-policies

<a name="iotsitewise_ListAccessPolicies_cli_topic"></a>

The following code example shows how to use list-access-policies.

AWS CLI
To list all access policies
The following list-access-policies example lists all access policies for a user who is a portal administrator.

```
aws iotsitewise list-access-policies \
    --identity-type {{USER}} \
    --identity-id {{a1b2c3d4e5-a1b2c3d4-5678-90ab-cdef-bbbbbEXAMPLE}}
```
Output:

```
{
    "accessPolicySummaries": [
        {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "identity": {
                "user": {
                    "id": "a1b2c3d4e5-a1b2c3d4-5678-90ab-cdef-bbbbbEXAMPLE"
                }
            },
            "resource": {
                "portal": {
                    "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
                }
            },
            "permission": "ADMINISTRATOR"
        }
    ]
}
```
For more information, see [Administering your portals](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/administer-portals.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [ListAccessPolicies](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/list-access-policies.html) in *AWS CLI Command Reference*.
