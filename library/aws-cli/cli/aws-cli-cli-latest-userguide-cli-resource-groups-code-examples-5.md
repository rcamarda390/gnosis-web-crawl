---
title: "Resource Groups examples using AWS CLI: untag"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Groups examples using AWS CLI: untag."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples-6.md
---

# Resource Groups examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Groups examples using AWS CLI: untag.

## untag

<a name="resource-groups_Untag_cli_topic"></a>

The following code example shows how to use untag.

AWS CLI
To remove tags from a resource group
The following untag example removes any tag with the specified key from the resource group itself, not its members.

```
aws resource-groups untag \
    --arn {{arn:aws:resource-groups:us-west-2:123456789012:group/tbq-WebServer}} \
    --keys {{QueryType}}
```
Output:

```
{
    "Arn": "arn:aws:resource-groups:us-west-2:123456789012:group/tbq-WebServer",
    "Keys": [
        "QueryType"
    ]
}
```
For more information, see [Manage tags](https://docs.aws.amazon.com/ARG/latest/userguide/tagging-resources.html) in the *AWS Resource Groups User Guide*.
+  For API details, see [Untag](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-groups/untag.html) in *AWS CLI Command Reference*.

## update-group-query

<a name="resource-groups_UpdateGroupQuery_cli_topic"></a>

The following code example shows how to use update-group-query.

AWS CLI
Example 1: To update the query for a tag-based resource group
The following update-group-query example updates the query attached to the specified tag-based resource group.

```
aws resource-groups update-group-query \
    --group-name {{tbq-WebServer}} \
    --resource-query '{{{"Type":"TAG_FILTERS_1_0", "Query":"{\"ResourceTypeFilters\":[\"AWS::EC2::Instance\"],\"TagFilters\":[{\"Key\":\"Name\", \"Values\":[\"WebServers\"]}]}"}}}'
```
Output:

```
{
    "GroupQuery": {
        "GroupName": "tbq-WebServer",
        "ResourceQuery": {
            "Type": "TAG_FILTERS_1_0",
            "Query": "{\"ResourceTypeFilters\":[\"AWS::EC2::Instance\"],\"TagFilters\":[{\"Key\":\"Name\", \"Values\":[\"WebServers\"]}]}"
        }
    }
}
```
For more information, see [Update Groups](https://docs.aws.amazon.com/ARG/latest/userguide/updating-resource-groups.html) in the *AWS Resource Groups User Guide*.
Example 2: To update the query for a CloudFormation stack-based resource group
The following update-group-query example updates the query attached to the specified AWS CloudFormation stack-based resource group.

```
aws resource-groups update-group-query \
    --group-name {{cbq-CFNstackgroup}} \
    --resource-query '{{{"Type": "CLOUDFORMATION_STACK_1_0", "Query": "{\"ResourceTypeFilters\":[\"AWS::AllSupported\"],\"StackIdentifier\":\"arn:aws:cloudformation:us-west-2:123456789012:stack/MyCFNStack/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111\"}"}}}'
```
Output:

## update-group-query (cont. 1)

```
{
    "GroupQuery": {
        "GroupName": "cbq-CFNstackgroup",
        "ResourceQuery": {
            "Type": "CLOUDFORMATION_STACK_1_0",
            "Query": "{\"ResourceTypeFilters\":[\"AWS::AllSupported\"],\"StackIdentifier\":\"arn:aws:cloudformation:us-west-2:123456789012:stack/MyCFNStack/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111\"}"
        }
    }
}
```
For more information, see [Update Groups](https://docs.aws.amazon.com/ARG/latest/userguide/updating-resource-groups.html) in the *AWS Resource Groups User Guide*.
+  For API details, see [UpdateGroupQuery](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-groups/update-group-query.html) in *AWS CLI Command Reference*.
