---
title: "AWS DMS examples using AWS CLI: start-metadata-model-conversion"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS DMS examples using AWS CLI: start-metadata-model-conversion."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-36.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-38.md
---

# AWS DMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS DMS examples using AWS CLI: start-metadata-model-conversion.

## start-metadata-model-conversion

<a name="database-migration-service_StartMetadataModelConversion_cli_topic"></a>

The following code example shows how to use start-metadata-model-conversion.

AWS CLI
To convert all objects in a schema
The following start-metadata-model-conversion example queues a conversion of all objects in the ExampleSchema schema to the target database format.

```
aws dms start-metadata-model-conversion \
    --migration-project-identifier {{arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --selection-rules '{{{"rules": [{"rule-type": "selection","rule-id": "1","rule-name": "1","object-locator": {"server-name": "example-source-server.us-west-2.rds.amazonaws.com", "schema-name": "ExampleSchema"},"rule-action": "explicit"}]}}}'
```
Output:

```
{
    "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Converting database schemas](https://docs.aws.amazon.com/dms/latest/userguide/schema-conversion-convert.html#schema-conversion-convert-steps) in the *AWS Database Migration Service User Guide*.
+  For API details, see [StartMetadataModelConversion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/start-metadata-model-conversion.html) in *AWS CLI Command Reference*.

## start-metadata-model-creation

<a name="database-migration-service_StartMetadataModelCreation_cli_topic"></a>

The following code example shows how to use start-metadata-model-creation.

AWS CLI
To create a metadata model for a SQL statement
The following start-metadata-model-creation example queues the creation of a metadata model for a SQL statement. The selection rule specifies the schema where the metadata model is placed, and --metadata-model-name provides a unique identifier for use in subsequent operations.

```
aws dms start-metadata-model-creation \
    --migration-project-identifier {{arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --selection-rules '{{{"rules": [{"rule-type": "selection", "rule-id": "1", "rule-name": "1", "object-locator": {"server-name": "example-source-server.us-west-2.rds.amazonaws.com", "database-name": "ExampleDatabase", "schema-name": "ExampleSchema"}, "rule-action": "explicit"}]}}}' \
    --metadata-model-name {{ExampleStatement}} \
    --properties StatementProperties={Definition="SELECT * FROM ExampleTable;"}
```
Output:

```
{
    "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Creating statement metadata models](https://docs.aws.amazon.com/dms/latest/userguide/sc-metadata-model.html#sc-metadata-model-creation) in the *AWS Database Migration Service User Guide*.
+  For API details, see [StartMetadataModelCreation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/start-metadata-model-creation.html) in *AWS CLI Command Reference*.
