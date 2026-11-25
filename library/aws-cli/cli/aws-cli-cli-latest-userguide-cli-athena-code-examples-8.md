---
title: "Athena examples using AWS CLI: list-data-catalogs"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Athena examples using AWS CLI: list-data-catalogs."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-athena-code-examples-9.md
---

# Athena examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_athena_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Athena examples using AWS CLI: list-data-catalogs.

## list-data-catalogs

<a name="athena_ListDataCatalogs_cli_topic"></a>

The following code example shows how to use list-data-catalogs.

AWS CLI
To list the data catalogs registered with Athena
The following list-data-catalogs example lists the data catalogs registered with Athena.

```
aws athena list-data-catalogs
```
Output:

```
{
    "DataCatalogsSummary": [
        {
            "CatalogName": "AwsDataCatalog",
            "Type": "GLUE"
        },
        {
            "CatalogName": "cw_logs_catalog",
            "Type": "LAMBDA"
        },
        {
            "CatalogName": "cw_metrics_catalog",
            "Type": "LAMBDA"
        }
    ]
}
```
For more information, see [Listing Registered Catalogs: list-data-catalogs](https://docs.aws.amazon.com/athena/latest/ug/datastores-hive-cli.html#datastores-hive-cli-listing-registered-catalogs) in the *Amazon Athena User Guide*.
+  For API details, see [ListDataCatalogs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/list-data-catalogs.html) in *AWS CLI Command Reference*.

## list-databases

<a name="athena_ListDatabases_cli_topic"></a>

The following code example shows how to use list-databases.

AWS CLI
To list the databases in a data catalog
The following list-databases example lists the databases in the AwsDataCatalog data catalog.

```
aws athena list-databases \
    --catalog-name {{AwsDataCatalog}}
```
Output:

```
{
    "DatabaseList": [
        {
            "Name": "default"
        },
        {
            "Name": "mydatabase"
        },
        {
            "Name": "newdb"
        },
        {
            "Name": "sampledb",
            "Description": "Sample database",
            "Parameters": {
                "CreatedBy": "Athena",
                "EXTERNAL": "TRUE"
            }
        },
        {
            "Name": "webdata"
        }
    ]
}
```
For more information, see [Listing Databases in a Catalog: list-databases](https://docs.aws.amazon.com/athena/latest/ug/datastores-hive-cli.html#datastores-hive-cli-listing-databases) in the *Amazon Athena User Guide*.
+  For API details, see [ListDatabases](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/list-databases.html) in *AWS CLI Command Reference*.

## list-named-queries

<a name="athena_ListNamedQueries_cli_topic"></a>

The following code example shows how to use list-named-queries.

AWS CLI
To list the named queries for a workgroup
The following list-named-queries example lists the named queries for the AthenaAdmin workgroup.

```
aws athena list-named-queries \
    --work-group {{AthenaAdmin}}
```
Output:

```
{
    "NamedQueryIds": [
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333"
    ]
}
```
For more information, see [Running SQL Queries Using Amazon Athena](https://docs.aws.amazon.com/athena/latest/ug/querying-athena-tables.html) in the *Amazon Athena User Guide*.
+  For API details, see [ListNamedQueries](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/athena/list-named-queries.html) in *AWS CLI Command Reference*.
