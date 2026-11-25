---
title: "AWS IoT SiteWise examples using AWS CLI: describe-project"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT SiteWise examples using AWS CLI: describe-project."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iotsitewise-code-examples-12.md
---

# AWS IoT SiteWise examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iotsitewise_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT SiteWise examples using AWS CLI: describe-project.

## describe-project

<a name="iotsitewise_DescribeProject_cli_topic"></a>

The following code example shows how to use describe-project.

AWS CLI
To describe a project
The following describe-project example describes a wind farm project.

```
aws iotsitewise describe-project \
    --project-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "projectId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "projectArn": "arn:aws:iotsitewise:us-west-2:123456789012:project/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
    "projectName": "Wind Farm 1",
    "portalId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "projectDescription": "Contains asset visualizations for Wind Farm #1 for Example Corp.",
    "projectCreationDate": "2020-02-20T21:58:43.362246001Z",
    "projectLastUpdateDate": "2020-02-20T21:58:43.362246095Z"
}
```
For more information, see [Viewing project details](https://docs.aws.amazon.com/iot-sitewise/latest/appguide/view-project-details.html) in the *AWS IoT SiteWise Monitor Application Guide*.
+  For API details, see [DescribeProject](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/describe-project.html) in *AWS CLI Command Reference*.

## disassociate-assets

<a name="iotsitewise_DisassociateAssets_cli_topic"></a>

The following code example shows how to use disassociate-assets.

AWS CLI
To disassociate a child asset from a parent asset
The following disassociate-assets example disassociates a wind turbine asset from a wind farm asset.

```
aws iotsitewise disassociate-assets \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE44444}} \
    --hierarchy-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE77777}} \
    --child-asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
This command produces no output.
For more information, see [Associating assets](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/add-associated-assets.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [DisassociateAssets](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/disassociate-assets.html) in *AWS CLI Command Reference*.

## get-asset-property-aggregates

<a name="iotsitewise_GetAssetPropertyAggregates_cli_topic"></a>

The following code example shows how to use get-asset-property-aggregates.

AWS CLI
To retrieve an asset property's aggregated average and count values
The following get-asset-property-aggregates example retrieves a wind turbine asset's average total power and count of total power data points for a 1 hour period in time.

```
aws iotsitewise get-asset-property-aggregates \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --property-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE66666}} \
    --start-date {{1580849400}} \
    --end-date {{1580853000}} \
    --aggregate-types {{AVERAGE}} {{COUNT}} \
    --resolution {{1h}}
```
Output:

```
{
    "aggregatedValues": [
        {
            "timestamp": 1580850000.0,
            "quality": "GOOD",
            "value": {
                "average": 8723.46538886233,
                "count": 12.0
            }
        }
    ]
}
```
For more information, see [Querying asset property aggregates](https://docs.aws.amazon.com/iot-sitewise/latest/userguide/aggregates.html) in the *AWS IoT SiteWise User Guide*.
+  For API details, see [GetAssetPropertyAggregates](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iotsitewise/get-asset-property-aggregates.html) in *AWS CLI Command Reference*.

## get-asset-property-value-history

<a name="iotsitewise_GetAssetPropertyValueHistory_cli_topic"></a>

The following code example shows how to use get-asset-property-value-history.

AWS CLI
To retrieve an asset property's historical values
The following get-asset-property-value-history example retrieves a wind turbine asset's total power values for a 20 minute period in time.

```
aws iotsitewise get-asset-property-value-history \
    --asset-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}} \
    --property-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE66666}} \
    --start-date {{1580851800}} \
    --end-date {{1580853000}}
```
Output:
