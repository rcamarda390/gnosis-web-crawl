---
title: "Resource Explorer examples using AWS CLI: list-indexes"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Resource Explorer examples using AWS CLI: list-indexes."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-resource-explorer-2-code-examples-6.md
---

# Resource Explorer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_resource-explorer-2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Resource Explorer examples using AWS CLI: list-indexes.

## list-indexes

<a name="resource-explorer-2_ListIndexes_cli_topic"></a>

The following code example shows how to use list-indexes.

AWS CLI
To list the AWS Regions where Resource Explorer has indexes
The following list-indexes example lists the indexes for all Regions where Resource Explorer has an index. The response specifies the type of each index, its AWS Region, and its ARN.

```
aws resource-explorer-2 list-indexes
```
Output:

```
{
    "Indexes": [
        {
            "Arn": "arn:aws:resource-explorer-2:us-west-2:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Region": "us-west-2",
            "Type": "AGGREGATOR"
        },
        {
            "Arn": "arn:aws:resource-explorer-2:us-east-1:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "Region": "us-east-1",
            "Type": "LOCAL"
        },
        {
            "Arn": "arn:aws:resource-explorer-2:us-east-2:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "Region": "us-east-2",
            "Type": "LOCAL"
        },
        {
            "Arn": "arn:aws:resource-explorer-2:us-west-1:123456789012:index/a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "Region": "us-west-1",
            "Type": "LOCAL"
        }
    ]
}
```
For more information about indexes, see [Checking which AWS Regions have Resource Explorer turned on](https://docs.aws.amazon.com/resource-explorer/latest/userguide/manage-service-check.html) in the *AWS Resource Explorer Users Guide*.
+  For API details, see [ListIndexes](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resource-explorer-2/list-indexes.html) in *AWS CLI Command Reference*.

## list-supported-resource-types

<a name="resource-explorer-2_ListSupportedResourceTypes_cli_topic"></a>

The following code example shows how to use list-supported-resource-types.

AWS CLI
To list the AWS Regions where Resource Explorer has indexes
The following list-supported-resource-types example lists all of the resource types currently supported by &AREXlong;. The example response includes a NextToken value, which indicates that there is more output available to retrieve with additional calls.

```
aws resource-explorer-2 list-supported-resource-types \
    --max-items {{10}}
```
Output:

## list-supported-resource-types (cont. 1)

```
{
    "ResourceTypes": [
        {
            "ResourceType": "cloudfront:cache-policy",
            "Service": "cloudfront"
        },
        {
            "ResourceType": "cloudfront:distribution",
            "Service": "cloudfront"
        },
        {
            "ResourceType": "cloudfront:function",
            "Service": "cloudfront"
        },
        {
            "ResourceType": "cloudfront:origin-access-identity",
            "Service": "cloudfront"
        },
        {
            "ResourceType": "cloudfront:origin-request-policy",
            "Service": "cloudfront"
        },
        {
            "ResourceType": "cloudfront:realtime-log-config",
            "Service": "cloudfront"
        },
        {
            "ResourceType": "cloudfront:response-headers-policy",
            "Service": "cloudfront"
        },
        {
            "ResourceType": "cloudwatch:alarm",
            "Service": "cloudwatch"
        },
        {
            "ResourceType": "cloudwatch:dashboard",
            "Service": "cloudwatch"
        },
        {
            "ResourceType": "cloudwatch:insight-rule",
            "Service": "cloudwatch"
        }
    ],
    "NextToken": "eyJOZXh0VG9rZW4iOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAxMH0="
}
```
To get the next part of the output, call the operation again, and pass the previous call's NextToken response value as the value for --starting-token. Repeat until NextToken is absent from the response.

```
aws resource-explorer-2 list-supported-resource-types \
    --max-items {{10}}  \
    --starting-token {{eyJOZXh0VG9rZW4iOiBudWxsLCAiYm90b190cnVuY2F0ZV9hbW91bnQiOiAxMH0=}}
```
Output:
