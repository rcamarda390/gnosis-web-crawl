---
title: "Athena examples using AWS CLI: delete-named-query"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Athena examples using AWS CLI: delete-named-query."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples-5.md
---

# Athena examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Athena examples using AWS CLI: delete-named-query.

## delete-named-query

<a name="athena_DeleteNamedQuery_cli_topic"></a>

The following code example shows how to use delete-named-query.

AWS CLI
To delete a named query
The following delete-named-query example deletes the named query that has the specified ID.

```
aws athena delete-named-query \
    --named-query-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Running SQL Queries Using Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/querying-athena-tables.html) in the *Amazon Athena User Guide*.
+  For API details, see [DeleteNamedQuery](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/delete-named-query.html) in *AWS CLI Command Reference*.

## delete-work-group

<a name="athena_DeleteWorkGroup_cli_topic"></a>

The following code example shows how to use delete-work-group.

AWS CLI
To delete a workgroup
The following delete-work-group example deletes the TeamB workgroup.

```
aws athena delete-work-group \
    --work-group {{TeamB}}
```
This command produces no output. To confirm the deletion, use aws athena list-work-groups.
For more information, see [Managing Workgroups](https://docs.aws.amazon.com/athena/latest/ug/workgroups-create-update-delete.html) in the *Amazon Athena User Guide*.
+  For API details, see [DeleteWorkGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/delete-work-group.html) in *AWS CLI Command Reference*.

## get-data-catalog

<a name="athena_GetDataCatalog_cli_topic"></a>

The following code example shows how to use get-data-catalog.

AWS CLI
To return information about a data catalog
The following get-data-catalog example returns information about the dynamo_db_catalog data catalog.

```
aws athena get-data-catalog \
    --name {{dynamo_db_catalog}}
```
Output:

```
{
    "DataCatalog": {
        "Name": "dynamo_db_catalog",
        "Description": "DynamoDB Catalog",
        "Type": "LAMBDA",
        "Parameters": {
            "catalog": "dynamo_db_catalog",
            "metadata-function": "arn:aws:lambda:us-west-2:123456789012:function:dynamo_db_lambda",
            "record-function": "arn:aws:lambda:us-west-2:123456789012:function:dynamo_db_lambda"
        }
    }
}
```
For more information, see [Showing Catalog Details: get-data-catalog](https://docs.aws.amazon.com/athena/latest/ug/datastores-hive-cli.html#datastores-hive-cli-showing-details-of-a-catalog) in the *Amazon Athena User Guide*.
+  For API details, see [GetDataCatalog](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/get-data-catalog.html) in *AWS CLI Command Reference*.

## get-database

<a name="athena_GetDatabase_cli_topic"></a>

The following code example shows how to use get-database.

AWS CLI
To return information about a database in a data catalog
The following get-database example returns information about the sampledb database in the AwsDataCatalog data catalog.

```
aws athena get-database \
    --catalog-name {{AwsDataCatalog}} \
    --database-name {{sampledb}}
```
Output:

```
{
    "Database": {
        "Name": "sampledb",
        "Description": "Sample database",
        "Parameters": {
            "CreatedBy": "Athena",
            "EXTERNAL": "TRUE"
        }
    }
}
```
For more information, see [Showing Database Details: get-database](https://docs.aws.amazon.com/athena/latest/ug/datastores-hive-cli.html#datastores-hive-cli-showing-details-of-a-database) in the *Amazon Athena User Guide*.
+  For API details, see [GetDatabase](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/get-database.html) in *AWS CLI Command Reference*.
