---
title: "DynamoDB examples using AWS CLI: untag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DynamoDB examples using AWS CLI: untag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-30.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-32.md
---

# DynamoDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DynamoDB examples using AWS CLI: untag-resource.

## untag-resource

<a name="dynamodb_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a DynamoDB resource
The following untag-resource example removes the tag with the key Owner from the MusicCollection table.

```
aws dynamodb untag-resource \
    --resource-arn {{arn:aws:dynamodb:us-west-2:123456789012:table/MusicCollection}} \
    --tag-keys {{Owner}}
```
This command produces no output.
For more information, see [Tagging for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dynamodb/untag-resource.html) in *AWS CLI Command Reference*.

## update-continuous-backups

<a name="dynamodb_UpdateContinuousBackups_cli_topic"></a>

The following code example shows how to use update-continuous-backups.

AWS CLI
To update continuous backup settings for a DynamoDB table
The following update-continuous-backups example enables point-in-time recovery for the MusicCollection table.

```
aws dynamodb update-continuous-backups \
    --table-name {{MusicCollection}} \
    --point-in-time-recovery-specification {{PointInTimeRecoveryEnabled=true}}
```
Output:

```
{
    "ContinuousBackupsDescription": {
        "ContinuousBackupsStatus": "ENABLED",
        "PointInTimeRecoveryDescription": {
            "PointInTimeRecoveryStatus": "ENABLED",
            "EarliestRestorableDateTime": 1576622404.0,
            "LatestRestorableDateTime": 1576622404.0
        }
    }
}
```
For more information, see [Point-in-time backups for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Point-in-time-recovery.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [UpdateContinuousBackups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dynamodb/update-continuous-backups.html) in *AWS CLI Command Reference*.

## update-contributor-insights

<a name="dynamodb_UpdateContributorInsights_cli_topic"></a>

The following code example shows how to use update-contributor-insights.

AWS CLI
To enable Contributor Insights on a table
The following update-contributor-insights example enables Contributor Insights on the MusicCollection table and the AlbumTitle-index global secondary index.

```
aws dynamodb update-contributor-insights \
    --table-name {{MusicCollection}} \
    --index-name {{AlbumTitle-index}} \
    --contributor-insights-action {{ENABLE}}
```
Output:

```
{
    "TableName": "MusicCollection",
    "IndexName": "AlbumTitle-index",
    "ContributorInsightsStatus": "ENABLING"
}
```
For more information, see [Analyzing Data Access Using CloudWatch Contributor Insights for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/contributorinsights.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [UpdateContributorInsights](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dynamodb/update-contributor-insights.html) in *AWS CLI Command Reference*.

## update-global-table-settings

<a name="dynamodb_UpdateGlobalTableSettings_cli_topic"></a>

The following code example shows how to use update-global-table-settings.

AWS CLI
To update provisioned write capacity settings on a DynamoDB global table
The following update-global-table-settings example sets the provisioned write capacity of the MusicCollection global table to 15.

```
aws dynamodb update-global-table-settings \
    --global-table-name {{MusicCollection}} \
    --global-table-provisioned-write-capacity-units {{15}}
```
Output:
