---
title: "AWS Glue examples using AWS CLI: create-table"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_glue_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Glue examples using AWS CLI: create-table."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glue-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glue-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-glue-code-examples-4.md
---

# AWS Glue examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_glue_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Glue examples using AWS CLI: create-table.

## create-table

<a name="glue_CreateTable_cli_topic"></a>

The following code example shows how to use create-table.

AWS CLI
Example 1: To create a table for a Kinesis data stream
The following create-table example creates a table in the AWS Glue Data Catalog that describes a Kinesis data stream.

```
aws glue create-table \
    --database-name {{tempdb}} \
    --table-input  '{{{"Name":"test-kinesis-input", "StorageDescriptor":{
            "Columns":[
                {"Name":"sensorid", "Type":"int"},
                {"Name":"currenttemperature", "Type":"int"},
                {"Name":"status", "Type":"string"}
            ],
            "Location":"my-testing-stream",
            "Parameters":{
                "typeOfData":"kinesis","streamName":"my-testing-stream",
                "kinesisUrl":"https://kinesis.us-west-2.amazonaws.com"
            },
            "SerdeInfo":{
                "SerializationLibrary":"org.openx.data.jsonserde.JsonSerDe"}
        },
        "Parameters":{
            "classification":"json"}
        }}}' \
    --profile {{my-profile}} \
    --endpoint-url {{https://glue.us-west-2.amazonaws.com}}
```
This command produces no output.
For more information, see [Defining Tables in the AWS Glue Data Catalog](https://docs.aws.amazon.com/glue/latest/dg/tables-described.html) in the *AWS Glue Developer Guide*.
Example 2: To create a table for a Kafka data store
The following create-table example creates a table in the AWS Glue Data Catalog that describes a Kafka data store.

## create-table (cont. 1)

```
aws glue create-table \
    --database-name {{tempdb}} \
    --table-input  '{{{"Name":"test-kafka-input", "StorageDescriptor":{
            "Columns":[
                {"Name":"sensorid", "Type":"int"},
                {"Name":"currenttemperature", "Type":"int"},
                {"Name":"status", "Type":"string"}
            ],
            "Location":"glue-topic",
            "Parameters":{
                "typeOfData":"kafka","topicName":"glue-topic",
                "connectionName":"my-kafka-connection"
            },
            "SerdeInfo":{
                "SerializationLibrary":"org.apache.hadoop.hive.serde2.OpenCSVSerde"}
        },
        "Parameters":{
            "separatorChar":","}
        }}}' \
    --profile {{my-profile}} \
    --endpoint-url {{https://glue.us-west-2.amazonaws.com}}
```
This command produces no output.
For more information, see [Defining Tables in the AWS Glue Data Catalog](https://docs.aws.amazon.com/glue/latest/dg/tables-described.html) in the *AWS Glue Developer Guide*.
Example 3: To create a table for a AWS S3 data store
The following create-table example creates a table in the AWS Glue Data Catalog that describes a AWS Simple Storage Service (AWS S3) data store.

## create-table (cont. 2)

```
aws glue create-table \
    --database-name {{tempdb}} \
    --table-input  '{{{"Name":"s3-output", "StorageDescriptor":{
            "Columns":[
                {"Name":"s1", "Type":"string"},
                {"Name":"s2", "Type":"int"},
                {"Name":"s3", "Type":"string"}
            ],
            "Location":"s3://amzn-s3-demo-bucket/",
            "SerdeInfo":{
                "SerializationLibrary":"org.openx.data.jsonserde.JsonSerDe"}
        },
        "Parameters":{
            "classification":"json"}
        }}}' \
    --profile {{my-profile}} \
    --endpoint-url {{https://glue.us-west-2.amazonaws.com}}
```
This command produces no output.
For more information, see [Defining Tables in the AWS Glue Data Catalog](https://docs.aws.amazon.com/glue/latest/dg/tables-described.html) in the *AWS Glue Developer Guide*.
+  For API details, see [CreateTable](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/glue/create-table.html) in *AWS CLI Command Reference*.
