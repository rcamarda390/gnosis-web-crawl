---
title: "Resource Groups examples using AWS CLI: get-group-query"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Groups examples using AWS CLI: get-group-query."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples-3.md
---

# Resource Groups examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Groups examples using AWS CLI: get-group-query.

## get-group-query

<a name="resource-groups_GetGroupQuery_cli_topic"></a>

The following code example shows how to use get-group-query.

AWS CLI
To get the query attached to a resource group
The following get-group-query example displays query attached to the specified resource group.

```
aws resource-groups get-group-query \
    --group-name {{tbq-WebServer}}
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
For more information, see [Creating query-based groups in AWS Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide/gettingstarted-query.html) in the *AWS Resource Groups User Guide*.
+  For API details, see [GetGroupQuery](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-groups/get-group-query.html) in *AWS CLI Command Reference*.

## get-group

<a name="resource-groups_GetGroup_cli_topic"></a>

The following code example shows how to use get-group.

AWS CLI
To get information about a resource group
The following get-group example displays details about the specified resource group. To get the query attached to the group, use get-group-query.

```
aws resource-groups get-group \
    --group-name {{tbq-WebServer}}
```
Output:

```
{
    "Group": {
        "GroupArn": "arn:aws:resource-groups:us-west-2:123456789012:group/tbq-WebServer",
        "Name": "tbq-WebServer",
        "Description": "A tag-based query resource group of WebServers."
    }
}
```
For more information, see [What are resource groups?](https://docs.aws.amazon.com/ARG/latest/userguide/resource-groups.html) in the *AWS Resource Groups User Guide*.
+  For API details, see [GetGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-groups/get-group.html) in *AWS CLI Command Reference*.

## get-tags

<a name="resource-groups_GetTags_cli_topic"></a>

The following code example shows how to use get-tags.

AWS CLI
To retrieve the tags attached to a resource group
The following get-tags example displays the tag key and value pairs attached to the specified resource group (the group itself, not its members).

```
aws resource-groups get-tags \
    --arn {{arn:aws:resource-groups:us-west-2:123456789012:group/tbq-WebServer}}
```
Output:

```
{
    "Arn": "arn:aws:resource-groups:us-west-2:123456789012:group/tbq-WebServer",
    "Tags": {
        "QueryType": "tags",
        "QueryResources": "ec2-instances"
    }
}
```
For more information, see [What are resource groups?](https://docs.aws.amazon.com/ARG/latest/userguide/resource-groups.html) in the *AWS Resource Groups User Guide*.
+  For API details, see [GetTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-groups/get-tags.html) in *AWS CLI Command Reference*.
