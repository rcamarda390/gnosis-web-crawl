---
title: "AWS IoT SiteWise examples using AWS CLI: batch-put-asset-property-value"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: batch-put-asset-property-value."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-3.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: batch-put-asset-property-value.

## batch-put-asset-property-value

<a name="iotsitewise_BatchPutAssetPropertyValue_cli_topic"></a>

The following code example shows how to use batch-put-asset-property-value.

AWS CLI
To send data to asset properties
The following batch-put-asset-property-value example sends power and temperature data to the asset properties identified by property aliases.

```
aws iotsitewise batch-put-asset-property-value \
    --cli-input-json {{file://batch-put-asset-property-value.json}}
```
Contents of batch-put-asset-property-value.json:

```
{
    "entries": [
        {
            "entryId": "1575691200-company-windfarm-3-turbine-7-power",
            "propertyAlias": "company-windfarm-3-turbine-7-power",
            "propertyValues": [
                {
                    "value": {
                        "doubleValue": 4.92
                    },
                    "timestamp": {
                        "timeInSeconds": 1575691200
                    },
                    "quality": "GOOD"
                }
            ]
        },
        {
            "entryId": "1575691200-company-windfarm-3-turbine-7-temperature",
            "propertyAlias": "company-windfarm-3-turbine-7-temperature",
            "propertyValues": [
                {
                    "value": {
                        "integerValue": 38
                    },
                    "timestamp": {
                        "timeInSeconds": 1575691200
                    }
                }
            ]
        }
    ]
}
```
Output:

```
{
    "errorEntries": []
}
```
For more information, see [Ingesting data using the AWS IoT SiteWise API](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/ingest-api.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [BatchPutAssetPropertyValue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/batch-put-asset-property-value.html) in *AWS CLI Command Reference*.

## create-access-policy

<a name="iotsitewise_CreateAccessPolicy_cli_topic"></a>

The following code example shows how to use create-access-policy.

AWS CLI
Example 1: To grant a user administrative access to a portal
The following create-access-policy example creates an access policy that grants a user administrative access to a web portal for a wind farm company.

```
aws iotsitewise create-access-policy \
    --cli-input-json {{file://create-portal-administrator-access-policy.json}}
```
Contents of create-portal-administrator-access-policy.json:

```
{
    "accessPolicyIdentity": {
        "user": {
            "id": "a1b2c3d4e5-a1b2c3d4-5678-90ab-cdef-bbbbbEXAMPLE"
        }
    },
    "accessPolicyPermission": "ADMINISTRATOR",
    "accessPolicyResource": {
        "portal": {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    }
}
```
Output:

```
{
    "accessPolicyId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "accessPolicyArn": "arn:aws:iotsitewise:us-west-2:123456789012:access-policy/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}
```
For more information, see [Adding or removing portal administrators](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/portal-change-admins.html) in the *AWS IoT SiteWise User Guide*.
Example 2: To grant a user read-only access to a project
The following create-access-policy example creates an access policy that grants a user read-only access to a wind farm project.

```
aws iotsitewise create-access-policy \
    --cli-input-json {{file://create-project-viewer-access-policy.json}}
```
Contents of create-project-viewer-access-policy.json:

```
{
    "accessPolicyIdentity": {
        "user": {
            "id": "a1b2c3d4e5-a1b2c3d4-5678-90ab-cdef-bbbbbEXAMPLE"
        }
    },
    "accessPolicyPermission": "VIEWER",
    "accessPolicyResource": {
        "project": {
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
        }
    }
}
```
Output:
