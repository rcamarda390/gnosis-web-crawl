---
title: "DynamoDB examples using AWS CLI: update-item"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DynamoDB examples using AWS CLI: update-item."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-32.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-34.md
---

# DynamoDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DynamoDB examples using AWS CLI: update-item.

## update-item

<a name="dynamodb_UpdateItem_cli_topic"></a>

The following code example shows how to use update-item.

AWS CLI
Example 1: To update an item in a table
The following update-item example updates an item in the MusicCollection table. It adds a new attribute (Year) and modifies the AlbumTitle attribute. All of the attributes in the item, as they appear after the update, are returned in the response.

```
aws dynamodb update-item \
    --table-name {{MusicCollection}} \
    --key {{file://key.json}} \
    --update-expression {{"SET #Y = :y, #AT = :t"}} \
    --expression-attribute-names {{file://expression-attribute-names.json}} \
    --expression-attribute-values {{file://expression-attribute-values.json}}  \
    --return-values {{ALL_NEW}} \
    --return-consumed-capacity {{TOTAL}} \
    --return-item-collection-metrics {{SIZE}}
```
Contents of key.json:

```
{
    "Artist": {"S": "Acme Band"},
    "SongTitle": {"S": "Happy Day"}
}
```
Contents of expression-attribute-names.json:

```
{
    "#Y":"Year", "#AT":"AlbumTitle"
}
```
Contents of expression-attribute-values.json:

```
{
    ":y":{"N": "2015"},
    ":t":{"S": "Louder Than Ever"}
}
```
Output:

## update-item (cont. 1)

```
{
    "Attributes": {
        "AlbumTitle": {
            "S": "Louder Than Ever"
        },
        "Awards": {
            "N": "10"
        },
        "Artist": {
            "S": "Acme Band"
        },
        "Year": {
            "N": "2015"
        },
        "SongTitle": {
            "S": "Happy Day"
        }
    },
    "ConsumedCapacity": {
        "TableName": "MusicCollection",
        "CapacityUnits": 3.0
    },
    "ItemCollectionMetrics": {
        "ItemCollectionKey": {
            "Artist": {
                "S": "Acme Band"
            }
        },
        "SizeEstimateRangeGB": [
            0.0,
            1.0
        ]
    }
}
```
For more information, see [Writing an Item](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html#WorkingWithItems.WritingData) in the *Amazon DynamoDB Developer Guide*.
Example 2: To update an item conditionally
The following update-item example updates an item in the MusicCollection table, but only if the existing item does not already have a Year attribute.

```
aws dynamodb update-item \
    --table-name {{MusicCollection}} \
    --key {{file://key.json}} \
    --update-expression {{"SET #Y = :y, #AT = :t"}} \
    --expression-attribute-names {{file://expression-attribute-names.json}} \
    --expression-attribute-values {{file://expression-attribute-values.json}}  \
    --condition-expression {{"attribute_not_exists(#Y)"}}
```
Contents of key.json:

```
{
    "Artist": {"S": "Acme Band"},
    "SongTitle": {"S": "Happy Day"}
}
```
Contents of expression-attribute-names.json:

```
{
    "#Y":"Year",
    "#AT":"AlbumTitle"
}
```
Contents of expression-attribute-values.json:

```
{
    ":y":{"N": "2015"},
    ":t":{"S": "Louder Than Ever"}
}
```
This command produces no output. DynamoDB updates the item only if it does not already have a Year attribute. If the item already has a Year attribute, the command fails with the following error.

## update-item (cont. 2)

```
An error occurred (ConditionalCheckFailedException) when calling the UpdateItem operation: The conditional request failed
```
For more information, see [Writing an Item](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html#WorkingWithItems.WritingData) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [UpdateItem](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dynamodb/update-item.html) in *AWS CLI Command Reference*.
