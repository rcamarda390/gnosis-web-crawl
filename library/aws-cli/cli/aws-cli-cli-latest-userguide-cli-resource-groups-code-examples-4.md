---
title: "Resource Groups examples using AWS CLI: put-group-configuration"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Groups examples using AWS CLI: put-group-configuration."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-groups-code-examples-5.md
---

# Resource Groups examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-groups_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Groups examples using AWS CLI: put-group-configuration.

## put-group-configuration

<a name="resource-groups_PutGroupConfiguration_cli_topic"></a>

The following code example shows how to use put-group-configuration.

AWS CLI
To attach a service configuration to a resource group
The following put-group-configuration example specifies that the resource group is to contain only Amazon EC2 capacity reservations for instances in the C5 or M5 families.

```
aws resource-groups put-group-configuration \
    --group {{MyTestGroup}} \
    --configuration {{file://config.json}}
```
Contents of config.json:

```
[
    {
        "Type": "AWS::EC2::HostManagement",
        "Parameters": [
            {
                "Name": "allowed-host-families",
                "Values": [ "c5", "m5" ]
            },
                {
                    "Name": "any-host-based-license-configuration",
                    "Values": [ "true" ]
                }
        ]
    },
    {
        "Type": "AWS::ResourceGroups::Generic",
        "Parameters": [
            {
                "Name": "allowed-resource-types",
                "Values": [ "AWS::EC2::Host" ]
            },
            {
                "Name": "deletion-protection",
                "Values": [ "UNLESS_EMPTY" ]
            }
        ]
    }
]
```
This command produces no output.
For more information, see [Service configurations for resource groups](https://docs.aws.amazon.com/ARG/latest/userguide/about-slg.html) in the *AWS Resource Groups User Guide*.
+  For API details, see [PutGroupConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-groups/put-group-configuration.html) in *AWS CLI Command Reference*.

## search-resources

<a name="resource-groups_SearchResources_cli_topic"></a>

The following code example shows how to use search-resources.

AWS CLI
To find resources that match a query
The following search-resources example retrieves a list of all AWS resources that match the specified query.

```
aws resource-groups search-resources \
    --resource-query {{file://query.json}}
```
Contents of query.json:

```
{
    "Type": "TAG_FILTERS_1_0",
    "Query": "{\"ResourceTypeFilters\":[\"AWS::EC2::Instance\"],\"TagFilters\":[{\"Key\":\"Patch Group\", \"Values\":[\"Dev\"]}]}"
}
```
Output:

```
{
    "ResourceIdentifiers": [
        {
            "ResourceArn": "arn:aws:ec2:us-west-2:123456789012:instance/i-01a23bc45d67890ef",
            "ResourceType": "AWS::EC2::Instance"
        }
    ]
}
```
For more information, see [Creating query-based groups in AWS Resource Groups](https://docs.aws.amazon.com/ARG/latest/userguide/gettingstarted-query.html) in the *AWS Resource Groups User Guide*.
+  For API details, see [SearchResources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-groups/search-resources.html) in *AWS CLI Command Reference*.

## tag

<a name="resource-groups_Tag_cli_topic"></a>

The following code example shows how to use tag.

AWS CLI
To attach a tag to a resource group
The following tag example attaches the specified tag key and value pairs to the specified resource group (the group itself, not its members).

```
aws resource-groups tag \
    --tags {{QueryType=tags,QueryResources=ec2-instances}} \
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
For more information, see [Manage tags](https://docs.aws.amazon.com/ARG/latest/userguide/tagging-resources.html) in the *AWS Resource Groups User Guide*.
+  For API details, see [Tag](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-groups/tag.html) in *AWS CLI Command Reference*.
