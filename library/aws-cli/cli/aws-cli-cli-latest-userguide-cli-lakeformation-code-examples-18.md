---
title: "Lake Formation examples using AWS CLI: search-tables-by-lf-tags (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lake Formation examples using AWS CLI: search-tables-by-lf-tags (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples-17.md
---

# Lake Formation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lake Formation examples using AWS CLI: search-tables-by-lf-tags (cont. 2).

## search-tables-by-lf-tags (cont. 2)

For more information, see [Viewing the resources that a LF-Tag is assigned to](https://docs.aws.amazon.com/lake-formation/latest/dg/TBAC-view-tag-resources.html) in the *AWS Lake Formation Developer Guide*.
+  For API details, see [SearchTablesByLfTags](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/search-tables-by-lf-tags.html) in *AWS CLI Command Reference*.

## start-query-planning

<a name="lakeformation_StartQueryPlanning_cli_topic"></a>

The following code example shows how to use start-query-planning.

AWS CLI
To process query statement
The following start-query-planning example submits a request to process a query statement.

```
aws lakeformation start-query-planning \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "QueryPlanningContext": {
        "CatalogId": "123456789012",
        "DatabaseName": "tpc"
    },
    "QueryString": "select * from dl_tpc_household_demographics_gov where hd_income_band_sk=9"
}
```
Output:

```
{
    "QueryId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
+  For API details, see [StartQueryPlanning](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/start-query-planning.html) in *AWS CLI Command Reference*.

## start-transaction

<a name="lakeformation_StartTransaction_cli_topic"></a>

The following code example shows how to use start-transaction.

AWS CLI
To start new transaction
The following start-transaction example starts a new transaction and returns its transaction ID.

```
aws lakeformation start-transaction \
    --transaction-type '{{READ_AND_WRITE}}'
```
Output:

```
{
    "TransactionId": "b014d972ca8347b89825e33c5774aec4"
}
```
+  For API details, see [StartTransaction](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/start-transaction.html) in *AWS CLI Command Reference*.

## update-lf-tag

<a name="lakeformation_UpdateLfTag_cli_topic"></a>

The following code example shows how to use update-lf-tag.

AWS CLI
To update LF-Tag definition
The following update-lf-tag example updates LF-Tag definition.

```
aws lakeformation update-lf-tag \
    --catalog-id '{{123456789111}}' \
    --tag-key '{{usergroup}}' \
    --tag-values-to-add '{{["admin"]}}'
```
This command produces no output.
For more information, see [Managing LF-Tags for metadata access control](https://docs.aws.amazon.com/lake-formation/latest/dg/managing-tags.html) in the *AWS Lake Formation Developer Guide*.
+  For API details, see [UpdateLfTag](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/update-lf-tag.html) in *AWS CLI Command Reference*.

## update-table-objects

<a name="lakeformation_UpdateTableObjects_cli_topic"></a>

The following code example shows how to use update-table-objects.

AWS CLI
To modify objects of governed table
The following update-table-objects example adds provided S3 objects to the specified governed table.

```
aws lakeformation update-table-objects \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "CatalogId": "123456789012",
    "DatabaseName": "tpc",
    "TableName": "dl_tpc_household_demographics_gov",
    "TransactionId": "12347a9f75424b9b915f6ff201d2a190",
    "WriteOperations": [{
        "AddObject": {
            "Uri": "s3://amzn-s3-demo-bucket/target/dl_tpc_household_demographics_gov/run-unnamed-1-part-block-0-r-00000-snappy-ff26b17504414fe88b302cd795eabd00.parquet",
            "ETag": "1234ab1fc50a316b149b4e1f21a73800",
            "Size": 42200
        }
    }]
}
```
This command produces no output.
+  For API details, see [UpdateTableObjects](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/update-table-objects.html) in *AWS CLI Command Reference*.
