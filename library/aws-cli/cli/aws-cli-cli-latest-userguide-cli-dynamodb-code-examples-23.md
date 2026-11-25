---
title: "DynamoDB examples using AWS CLI: list-tags-of-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DynamoDB examples using AWS CLI: list-tags-of-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-22.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-24.md
---

# DynamoDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DynamoDB examples using AWS CLI: list-tags-of-resource.

## list-tags-of-resource

<a name="dynamodb_ListTagsOfResource_cli_topic"></a>

The following code example shows how to use list-tags-of-resource.

AWS CLI
Example 1: To list tags of a DynamoDB resource
The following list-tags-of-resource example displays tags for the MusicCollection table.

```
aws dynamodb list-tags-of-resource \
    --resource-arn {{arn:aws:dynamodb:us-west-2:123456789012:table/MusicCollection}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "Owner",
            "Value": "blueTeam"
        },
        {
            "Key": "Environment",
            "Value": "Production"
        }
    ]
}
```
For more information, see [Tagging for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html) in the *Amazon DynamoDB Developer Guide*.
Example 2: To limit the number of tags returned
The following list-tags-of-resource example limits the number of tags returned to 1. The response includes a NextToken value with which to retrieve the next page of results.

```
aws dynamodb list-tags-of-resource \
    --resource-arn {{arn:aws:dynamodb:us-west-2:123456789012:table/MusicCollection}} \
    --max-items {{1}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "Owner",
            "Value": "blueTeam"
        }
    ],
    "NextToken": "abCDeFGhiJKlmnOPqrSTuvwxYZ1aBCdEFghijK7LM51nOpqRSTuv3WxY3ZabC5dEFGhI2Jk3LmnoPQ6RST9"
}
```
For more information, see [Tagging for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html) in the *Amazon DynamoDB Developer Guide*.
Example 3: To retrieve the next page of results
The following list-tags-of-resource example uses the NextToken value from a previous call to the list-tags-of-resource command to retrieve another page of results. Since the response in this case does not include a NextToken value, we know that we have reached the end of the results.

## list-tags-of-resource (cont. 1)

```
aws dynamodb list-tags-of-resource \
    --resource-arn {{arn:aws:dynamodb:us-west-2:123456789012:table/MusicCollection}} \
    --starting-token {{abCDeFGhiJKlmnOPqrSTuvwxYZ1aBCdEFghijK7LM51nOpqRSTuv3WxY3ZabC5dEFGhI2Jk3LmnoPQ6RST9}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "Environment",
            "Value": "Production"
        }
    ]
}
```
For more information, see [Tagging for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Tagging.html) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [ListTagsOfResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dynamodb/list-tags-of-resource.html) in *AWS CLI Command Reference*.
