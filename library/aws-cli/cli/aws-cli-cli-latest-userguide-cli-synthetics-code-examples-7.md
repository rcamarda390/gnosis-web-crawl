---
title: "CloudWatch Synthetics examples using AWS CLI: list-group-resources"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_synthetics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Synthetics examples using AWS CLI: list-group-resources."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples-8.md
---

# CloudWatch Synthetics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_synthetics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Synthetics examples using AWS CLI: list-group-resources.

## list-group-resources

<a name="synthetics_ListGroupResources_cli_topic"></a>

The following code example shows how to use list-group-resources.

AWS CLI
To return a list of the ARNs of the canaries that are associated with the specified group
The following list-group-resources example returns a list of the ARNs of the canaries that are associated with the group named demo_group.

```
aws synthetics list-group-resources \
    --group-identifier {{demo_group}}
```
Output:

```
{
    "Resources": [
        "arn:aws:synthetics:us-west-2:123456789012:canary:demo_canary"
    ]
}
```
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListGroupResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/list-group-resources.html) in *AWS CLI Command Reference*.

## list-groups

<a name="synthetics_ListGroups_cli_topic"></a>

The following code example shows how to use list-groups.

AWS CLI
To return a list of all groups in the account
The following list-groups example returns a list of all groups in the account.

```
aws synthetics list-groups
```
Output:

```
{
    "Groups": [
        {
            "Id": "example123",
            "Name": "demo_group",
            "Arn": "arn:aws:synthetics:us-west-2:123456789012:group:example123"
        }
    ]
}
```
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListGroups](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/list-groups.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="synthetics_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
Example 1: To display the tags associated with a canary
The following list-tags-for-resource example returns the tags associated with a canary named demo_canary.

```
aws synthetics list-tags-for-resource \
    --resource-arn {{arn:aws:synthetics:us-west-2:123456789012:canary:demo_canary}}
```
Output:

```
{
    "Tags": {
        "blueprint": "heartbeat"
    }
}
```
Example 2: To display the tags associated with a group
The following list-tags-for-resource example returns the tags associated with a group named demo_group.

```
aws  synthetics list-tags-for-resource \
    --resource-arn {{arn:aws:synthetics:us-west-2:123456789012:group:example123}}
```
Output:

```
{
    "Tags": {
        "team": "Devops"
    }
}
```
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## start-canary

<a name="synthetics_StartCanary_cli_topic"></a>

The following code example shows how to use start-canary.

AWS CLI
To run a canary
The following start-canary example runs a canary named demo_canary.

```
aws synthetics start-canary \
    --name {{demo_canary}}
```
This command produces no output.
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [StartCanary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/start-canary.html) in *AWS CLI Command Reference*.
