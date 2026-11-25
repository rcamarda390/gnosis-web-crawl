---
title: "Lake Formation examples using AWS CLI: delete-data-cells-filter"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Lake Formation examples using AWS CLI: delete-data-cells-filter."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-lakeformation-code-examples-6.md
---

# Lake Formation examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_lakeformation_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Lake Formation examples using AWS CLI: delete-data-cells-filter.

## delete-data-cells-filter

<a name="lakeformation_DeleteDataCellsFilter_cli_topic"></a>

The following code example shows how to use delete-data-cells-filter.

AWS CLI
To delete data cell filter
The following delete-data-cells-filter example deletes given data cell filter.

```
aws lakeformation delete-data-cells-filter \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "TableCatalogId": "123456789111",
    "DatabaseName": "tpc",
    "TableName": "dl_tpc_promotion",
    "Name": "developer_promotion"
}
```
This command produces no output.
For more information, see [Data filtering and cell-level security in Lake Formation](https://docs.aws.amazon.com/lake-formation/latest/dg/data-filtering.html) in the *AWS Lake Formation Developer Guide*.
+  For API details, see [DeleteDataCellsFilter](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/delete-data-cells-filter.html) in *AWS CLI Command Reference*.

## delete-lf-tag

<a name="lakeformation_DeleteLfTag_cli_topic"></a>

The following code example shows how to use delete-lf-tag.

AWS CLI
To delete LF-Tag definition
The following delete-lf-tag example deletes LF-Tag definition.

```
aws lakeformation delete-lf-tag \
    --catalog-id '{{123456789111}}' \
    --tag-key '{{usergroup}}'
```
This command produces no output.
For more information, see [Managing LF-Tags for metadata access control](https://docs.aws.amazon.com/lake-formation/latest/dg/managing-tags.html) in the *AWS Lake Formation Developer Guide*.
+  For API details, see [DeleteLfTag](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/delete-lf-tag.html) in *AWS CLI Command Reference*.

## delete-objects-on-cancel

<a name="lakeformation_DeleteObjectsOnCancel_cli_topic"></a>

The following code example shows how to use delete-objects-on-cancel.

AWS CLI
To delete object when transaction is cancelled
The following delete-objects-on-cancel example deletes the listed s3 object when the transaction is cancelled.

```
aws lakeformation delete-objects-on-cancel \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "CatalogId": "123456789012",
    "DatabaseName": "tpc",
    "TableName": "dl_tpc_household_demographics_gov",
    "TransactionId": "1234d972ca8347b89825e33c5774aec4",
    "Objects": [{
        "Uri": "s3://amzn-s3-demo-bucket/target/dl_tpc_household_demographics_gov/run-unnamed-1-part-block-0-r-00000-snappy-ff26b17504414fe88b302cd795eabd00.parquet",
        "ETag": "1234ab1fc50a316b149b4e1f21a73800"
    }]
}
```
This command produces no output.
+  For API details, see [DeleteObjectsOnCancel](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/delete-objects-on-cancel.html) in *AWS CLI Command Reference*.

## deregister-resource

<a name="lakeformation_DeregisterResource_cli_topic"></a>

The following code example shows how to use deregister-resource.

AWS CLI
To deregister data lake storage
The following deregister-resource example deregisters the resource as managed by the Lake Formation.

```
aws lakeformation deregister-resource \
    --cli-input-json {{file://input.json}}
```
Contents of input.json:

```
{
    "ResourceArn": "arn:aws:s3:::amzn-s3-demo-bucket"
}
```
This command produces no output.
For more information, see [Adding an Amazon S3 location to your data lake](https://docs.aws.amazon.com/lake-formation/latest/dg/register-data-lake.html) in the *AWS Lake Formation Developer Guide*.
+  For API details, see [DeregisterResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lakeformation/deregister-resource.html) in *AWS CLI Command Reference*.
