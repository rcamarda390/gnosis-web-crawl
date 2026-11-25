---
title: "Athena examples using AWS CLI: tag-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Athena examples using AWS CLI: tag-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples-12.md
---

# Athena examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Athena examples using AWS CLI: tag-resource.

## tag-resource

<a name="athena_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add a tag to a resource
The following tag-resource example adds three tags to the dynamo_db_catalog data catalog.

```
aws athena tag-resource \
    --resource-arn {{arn:aws:athena:us-west-2:123456789012:datacatalog/dynamo_db_catalog}} \
    --tags {{Key=Organization,Value=Retail}} {{Key=Division,Value=Mountain}} {{Key=Product_Line,Value=Shoes}} {{Key=Location,Value=Denver}}
```
This command produces no output. To see the result, use aws athena list-tags-for-resource --resource-arn arn:aws:athena:us-west-2:123456789012:datacatalog/dynamo_db_catalog.
For more information, see [Adding tags to a resource: tag-resource](https://docs.aws.amazon.com/athena/latest/ug/tags-operations.html#tags-operations-examples-cli-tag-resource) in the *Amazon Athena User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="athena_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a resource
The following untag-resource example removes the Specialization and Focus keys and their associated values from the dynamo_db_catalog data catalog resource.

```
aws athena untag-resource \
    --resource-arn {{arn:aws:athena:us-west-2:123456789012:datacatalog/dynamo_db_catalog}} \
    --tag-keys {{Specialization}} {{Focus}}
```
This command produces no output. To see the results, use the list-tags-for-resource command.
For more information, see [Removing tags from a resource: untag-resource](https://docs.aws.amazon.com/athena/latest/ug/tags-operations.html#tags-operations-examples-cli-untag-resource) in the *Amazon Athena User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/untag-resource.html) in *AWS CLI Command Reference*.

## update-data-catalog

<a name="athena_UpdateDataCatalog_cli_topic"></a>

The following code example shows how to use update-data-catalog.

AWS CLI
To update a data catalog
The following update-data-catalog example updates the Lambda function and description of the cw_logs_catalog data catalog.

```
aws athena update-data-catalog \
    --name {{cw_logs_catalog}} \
    --type {{LAMBDA}} \
    --description {{"New CloudWatch Logs Catalog"}} \
    --parameters {{function=arn:aws:lambda:us-west-2:123456789012:function:new_cw_logs_lambda}}
```
This command produces no output. To see the result, use aws athena get-data-catalog --name cw_logs_catalog.
For more information, see [Updating a Catalog: update-data-catalog](https://docs.aws.amazon.com/athena/latest/ug/datastores-hive-cli.html#datastores-hive-cli-updating-a-catalog) in the *Amazon Athena User Guide*.
+  For API details, see [UpdateDataCatalog](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/update-data-catalog.html) in *AWS CLI Command Reference*.

## update-work-group

<a name="athena_UpdateWorkGroup_cli_topic"></a>

The following code example shows how to use update-work-group.

AWS CLI
To update a workgroup
The following update-work-group example disables the Data_Analyst_Group workgroup. Users cannot run or create queries in the disabled workgroup, but can still view metrics, data usage limit controls, workgroup settings, query history, and saved queries.

```
aws athena update-work-group \
    --work-group {{Data_Analyst_Group}} \
    --state {{DISABLED}}
```
This command produces no output. To verify the change in state, use aws athena get-work-group --work-group Data_Analyst_Group and check the State property in the output.
For more information, see [Managing Workgroups](https://docs.aws.amazon.com/athena/latest/ug/workgroups-create-update-delete.html) in the *Amazon Athena User Guide*.
+  For API details, see [UpdateWorkGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/update-work-group.html) in *AWS CLI Command Reference*.
