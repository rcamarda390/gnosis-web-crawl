---
title: "Resource Groups Tagging API examples using AWS CLI: tag-resources"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups-tagging-api_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Groups Tagging API examples using AWS CLI: tag-resources."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-tagging-api-code-examples.md
---

# Resource Groups Tagging API examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups-tagging-api_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Groups Tagging API examples using AWS CLI: tag-resources.

## tag-resources

<a name="resource-groups-tagging-api_TagResources_cli_topic"></a>

The following code example shows how to use tag-resources.

AWS CLI
To attach a tag to a resource
The following tag-resources example tags the specified resource with a key name and value.

```
aws resourcegroupstaggingapi tag-resources \
    --resource-arn-list {{arn:aws:s3:::MyProductionBucket}} \
    --tags {{Environment=Production,CostCenter=1234}}
```
Output:

```
{
    "FailedResourcesMap": {}
}
```
For more information, see [Managing tags with Tag Editor](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging-resources.html) in the *Tagging AWS Resources and Tag Editor User Guide*.
+  For API details, see [TagResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resourcegroupstaggingapi/tag-resources.html) in *AWS CLI Command Reference*.

## untag-resources

<a name="resource-groups-tagging-api_UntagResources_cli_topic"></a>

The following code example shows how to use untag-resources.

AWS CLI
To remove a tag from a resource
The following untag-resources example removes the specified tag keys and any associated values from the specified resource.

```
aws resourcegroupstaggingapi untag-resources \
    --resource-arn-list {{arn:aws:s3:::amzn-s3-demo-bucket}} \
    --tag-keys {{Environment}} {{CostCenter}}
```
Output:

```
{
    "FailedResourcesMap": {}
}
```
For more information, see [Managing tags with Tag Editor](https://docs.aws.amazon.com/tag-editor/latest/userguide/tagging-resources.html) in the *Tagging AWS Resources and Tag Editor User Guide*.
+  For API details, see [UntagResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resourcegroupstaggingapi/untag-resources.html) in *AWS CLI Command Reference*.
