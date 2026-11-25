---
title: "DynamoDB examples using AWS CLI: delete-item (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DynamoDB examples using AWS CLI: delete-item (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-13.md
---

# DynamoDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DynamoDB examples using AWS CLI: delete-item (cont. 1).

## delete-item (cont. 1)

```
aws dynamodb delete-item \
    --table-name {{ProductCatalog}} \
    --key '{{{"Id":{"N":"456"}}}}' \
    --condition-expression {{"(ProductCategory IN (:cat1, :cat2)) and (#P between :lo and :hi)"}} \
    --expression-attribute-names {{file://names.json}} \
    --expression-attribute-values {{file://values.json}} \
    --return-values {{ALL_OLD}}
```
Contents of names.json:

```
{
    "#P": "Price"
}
```
Contents of values.json:

```
{
    ":cat1": {"S": "Sporting Goods"},
    ":cat2": {"S": "Gardening Supplies"},
    ":lo": {"N": "500"},
    ":hi": {"N": "600"}
}
```
Output:

```
{
    "Attributes": {
        "Id": {
            "N": "456"
        },
        "Price": {
            "N": "550"
        },
        "ProductCategory": {
            "S": "Sporting Goods"
        }
    }
}
```
For more information, see [Writing an Item](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html#WorkingWithItems.WritingData) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DeleteItem](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dynamodb/delete-item.html) in *AWS CLI Command Reference*.

## delete-table

<a name="dynamodb_DeleteTable_cli_topic"></a>

The following code example shows how to use delete-table.

AWS CLI
To delete a table
The following delete-table example deletes the MusicCollection table.

```
aws dynamodb delete-table \
    --table-name {{MusicCollection}}
```
Output:

```
{
    "TableDescription": {
        "TableStatus": "DELETING",
        "TableSizeBytes": 0,
        "ItemCount": 0,
        "TableName": "MusicCollection",
        "ProvisionedThroughput": {
            "NumberOfDecreasesToday": 0,
            "WriteCapacityUnits": 5,
            "ReadCapacityUnits": 5
        }
    }
}
```
For more information, see [Deleting a Table](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.Basics.html#WorkingWithTables.Basics.DeleteTable) in the *Amazon DynamoDB Developer Guide*.
+  For API details, see [DeleteTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dynamodb/delete-table.html) in *AWS CLI Command Reference*.

## describe-backup

<a name="dynamodb_DescribeBackup_cli_topic"></a>

The following code example shows how to use describe-backup.

AWS CLI
To get information about an existing backup of a table
The following describe-backup example displays information about the specified existing backup.

```
aws dynamodb describe-backup \
    --backup-arn {{arn:aws:dynamodb:us-west-2:123456789012:table/MusicCollection/backup/01576616366715-b4e58d3a}}
```
Output:
