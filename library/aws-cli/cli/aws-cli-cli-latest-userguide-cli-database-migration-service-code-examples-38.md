---
title: "AWS DMS examples using AWS CLI: start-metadata-model-export-as-script"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS DMS examples using AWS CLI: start-metadata-model-export-as-script."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-37.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-39.md
---

# AWS DMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS DMS examples using AWS CLI: start-metadata-model-export-as-script.

## start-metadata-model-export-as-script

<a name="database-migration-service_StartMetadataModelExportAsScript_cli_topic"></a>

The following code example shows how to use start-metadata-model-export-as-script.

AWS CLI
To export converted metadata models as DDL scripts
The following start-metadata-model-export-as-script example queues an export of converted metadata models for all objects in the ExampleSchema schema as data definition language (DDL) scripts to the Amazon S3 bucket associated with the migration project.

```
aws dms start-metadata-model-export-as-script \
    --migration-project-identifier {{arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --selection-rules '{{{"rules": [{"rule-type": "selection","rule-id": "1","rule-name": "1","object-locator": {"server-name": "example-target-server.us-west-2.rds.amazonaws.com", "schema-name": "ExampleSchema"},"rule-action": "explicit"}]}}}' \
    --origin {{TARGET}} \
    --file-name {{ExampleScript}}
```
Output:

```
{
    "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Saving your converted code to a SQL file](https://docs.aws.amazon.com/dms/latest/userguide/schema-conversion-save-apply.html#schema-conversion-save) in the *AWS Database Migration Service User Guide*.
+  For API details, see [StartMetadataModelExportAsScript](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/start-metadata-model-export-as-script.html) in *AWS CLI Command Reference*.

## start-metadata-model-export-to-target

<a name="database-migration-service_StartMetadataModelExportToTarget_cli_topic"></a>

The following code example shows how to use start-metadata-model-export-to-target.

AWS CLI
To export converted metadata models to the target database
The following start-metadata-model-export-to-target example queues an export of converted metadata models for all objects in the ExampleSchema schema to the target database.

```
aws dms start-metadata-model-export-to-target \
    --migration-project-identifier {{arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --selection-rules '{{{"rules": [{"rule-type": "selection","rule-id": "1","rule-name": "1","object-locator": {"server-name": "example-target-server.us-west-2.rds.amazonaws.com", "schema-name": "ExampleSchema"},"rule-action": "explicit"}]}}}' \
    --overwrite-extension-pack
```
Output:

```
{
    "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Applying your converted code](https://docs.aws.amazon.com/dms/latest/userguide/schema-conversion-save-apply.html#schema-conversion-apply) in the *AWS Database Migration Service User Guide*.
+  For API details, see [StartMetadataModelExportToTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/start-metadata-model-export-to-target.html) in *AWS CLI Command Reference*.
