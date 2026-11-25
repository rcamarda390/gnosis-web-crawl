---
title: "AWS DMS examples using AWS CLI: remove-tags-from-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS DMS examples using AWS CLI: remove-tags-from-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-35.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-database-migration-service-code-examples-37.md
---

# AWS DMS examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_database-migration-service_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS DMS examples using AWS CLI: remove-tags-from-resource.

## remove-tags-from-resource

<a name="database-migration-service_RemoveTagsFromResource_cli_topic"></a>

The following code example shows how to use remove-tags-from-resource.

AWS CLI
To remove tags from a replication instance
The following remove-tags-from-resource example removes tags from a replication instance.

```
aws dms remove-tags-from-resource \
    --resource-arn {{arn:aws:dms:us-west-2:123456789012:rep:T3OM7OUB5NM2LCVZF7JPGJRNUE}} \
    --tag-keys {{Environment}} {{Project}}
```
This command produces no output.
For more information, see [Tagging Resources](https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Tagging.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [RemoveTagsFromResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/remove-tags-from-resource.html) in *AWS CLI Command Reference*.

## start-extension-pack-association

<a name="database-migration-service_StartExtensionPackAssociation_cli_topic"></a>

The following code example shows how to use start-extension-pack-association.

AWS CLI
To apply an extension pack to the target database
The following start-extension-pack-association example queues the application of an extension pack to the target database.

```
aws dms start-extension-pack-association \
    --migration-project-identifier {{arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS}}
```
Output:

```
{
    "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Using extension packs](https://docs.aws.amazon.com/dms/latest/userguide/extension-pack.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [StartExtensionPackAssociation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/start-extension-pack-association.html) in *AWS CLI Command Reference*.

## start-metadata-model-assessment

<a name="database-migration-service_StartMetadataModelAssessment_cli_topic"></a>

The following code example shows how to use start-metadata-model-assessment.

AWS CLI
To assess all objects in a schema
The following start-metadata-model-assessment example queues an assessment of the conversion complexity for all objects in the ExampleSchema schema.

```
aws dms start-metadata-model-assessment \
    --migration-project-identifier {{arn:aws:dms:us-west-2:123456789012:migration-project:EXAMPLEABCDEFGHIJKLMNOPQRS}} \
    --selection-rules '{{{"rules": [{"rule-type": "selection","rule-id": "1","rule-name": "1","object-locator": {"server-name": "example-source-server.us-west-2.rds.amazonaws.com", "schema-name": "ExampleSchema"},"rule-action": "explicit"}]}}}'
```
Output:

```
{
    "RequestIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Creating database migration assessment reports](https://docs.aws.amazon.com/dms/latest/userguide/assessment-reports.html) in the *AWS Database Migration Service User Guide*.
+  For API details, see [StartMetadataModelAssessment](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/dms/start-metadata-model-assessment.html) in *AWS CLI Command Reference*.
