---
title: "DynamoDB examples using AWS CLI: query"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use DynamoDB examples using AWS CLI: query."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-24.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-dynamodb-code-examples-26.md
---

# DynamoDB examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_dynamodb_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use DynamoDB examples using AWS CLI: query.

## query

<a name="dynamodb_Query_cli_topic"></a>

The following code example shows how to use query.

AWS CLI
Example 1: To query a table
The following query example queries items in the MusicCollection table. The table has a hash-and-range primary key (Artist and SongTitle), but this query only specifies the hash key value. It returns song titles by the artist named "No One You Know".

```
aws dynamodb query \
    --table-name {{MusicCollection}} \
    --projection-expression {{"SongTitle"}} \
    --key-condition-expression {{"Artist = :v1"}} \
    --expression-attribute-values {{file://expression-attributes.json}} \
    --return-consumed-capacity {{TOTAL}}
```
Contents of expression-attributes.json:

```
{
    ":v1": {"S": "No One You Know"}
}
```
Output:

```
{
    "Items": [
        {
            "SongTitle": {
                "S": "Call Me Today"
            }
        },
        {
            "SongTitle": {
                "S": "Scared of My Shadow"
            }
        }
    ],
    "Count": 2,
    "ScannedCount": 2,
    "ConsumedCapacity": {
        "TableName": "MusicCollection",
        "CapacityUnits": 0.5
    }
}
```
For more information, see [Working with Queries in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.html) in the *Amazon DynamoDB Developer Guide*.
Example 2: To query a table using strongly consistent reads and traverse the index in descending order
The following query example performs the same query as the first example, but returns results in reverse order and uses strongly consistent reads.

```
aws dynamodb query \
    --table-name {{MusicCollection}} \
    --projection-expression {{"SongTitle"}} \
    --key-condition-expression {{"Artist = :v1"}} \
    --expression-attribute-values {{file://expression-attributes.json}} \
    --consistent-read \
    --no-scan-index-forward \
    --return-consumed-capacity {{TOTAL}}
```
Contents of expression-attributes.json:

```
{
    ":v1": {"S": "No One You Know"}
}
```
Output:

## query (cont. 1)

```
{
    "Items": [
        {
            "SongTitle": {
                "S": "Scared of My Shadow"
            }
        },
        {
            "SongTitle": {
                "S": "Call Me Today"
            }
        }
    ],
    "Count": 2,
    "ScannedCount": 2,
    "ConsumedCapacity": {
        "TableName": "MusicCollection",
        "CapacityUnits": 1.0
    }
}
```
For more information, see [Working with Queries in DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Query.html) in the *Amazon DynamoDB Developer Guide*.
Example 3: To filter out specific results
The following query example queries the MusicCollection but excludes results with specific values in the AlbumTitle attribute. Note that this does not affect the ScannedCount or ConsumedCapacity, because the filter is applied after the items have been read.

```
aws dynamodb query \
    --table-name {{MusicCollection}} \
    --key-condition-expression {{"#n1 = :v1"}} \
    --filter-expression {{"NOT (#n2 IN (:v2, :v3))"}} \
    --expression-attribute-names {{file://names.json}} \
    --expression-attribute-values {{file://values.json}} \
    --return-consumed-capacity {{TOTAL}}
```
Contents of values.json:

```
{
    ":v1": {"S": "No One You Know"},
    ":v2": {"S": "Blue Sky Blues"},
    ":v3": {"S": "Greatest Hits"}
}
```
Contents of names.json:

```
{
    "#n1": "Artist",
    "#n2": "AlbumTitle"
}
```
Output:
