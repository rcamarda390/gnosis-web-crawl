---
title: "HealthOmics examples using AWS CLI: get-share"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: get-share."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-15.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: get-share.

## get-share

<a name="omics_GetShare_cli_topic"></a>

The following code example shows how to use get-share.

AWS CLI
To retrieves the metadata about a share of a HealthOmics analytics data
The following get-share example retrieves the metadata for a cross-account share of analytics data.

```
aws omics get-share \
    --share-id {{"495c21bedc889d07d0ab69d710a6841e-dd75ab7a1a9c384fa848b5bd8e5a7e0a"}}
```
Output:

```
{
    "share": {
        "shareId": "495c21bedc889d07d0ab69d710a6841e-dd75ab7a1a9c384fa848b5bd8e5a7e0a",
        "shareName": "my_Share-123",
        "resourceArn": "arn:aws:omics:us-west-2:123456789111:variantStore/omics_dev_var_store",
        "principalSubscriber": "123456789012",
        "ownerId": "123456789111",
        "status": "PENDING"
    }
}
```
For more information, see [Cross-account sharing](https://docs.aws.amazon.com/omics/latest/dev/cross-account-sharing.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [GetShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/get-share.html) in *AWS CLI Command Reference*.

## get-variant-import-job

<a name="omics_GetVariantImportJob_cli_topic"></a>

The following code example shows how to use get-variant-import-job.

AWS CLI
To view a variant import job
The following get-variant-import-job example gets details about a variant import job.

```
aws omics get-variant-import-job \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:

```
{
    "creationTime": "2022-11-23T22:42:50.037812Z",
    "destinationName": "my_var_store",
    "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
    "items": [
        {
            "jobStatus": "IN_PROGRESS",
            "source": "s3://amzn-s3-demo-bucket/Homo_sapiens_assembly38.known_indels.vcf.gz"
        }
    ],
    "roleArn": "arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ",
    "runLeftNormalization": false,
    "status": "IN_PROGRESS",
    "updateTime": "2022-11-23T22:43:05.898309Z"
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [GetVariantImportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/get-variant-import-job.html) in *AWS CLI Command Reference*.

## get-variant-store

<a name="omics_GetVariantStore_cli_topic"></a>

The following code example shows how to use get-variant-store.

AWS CLI
To view a variant store
The following get-variant-store example gets details about a variant store.

```
aws omics get-variant-store \
    --name {{my_var_store}}
```
Output:

```
{
    "creationTime": "2022-11-23T22:09:07.534499Z",
    "id": "02dexmplcfdd",
    "name": "my_var_store",
    "reference": {
        "referenceArn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890"
    },
    "status": "CREATING",
    "storeArn": "arn:aws:omics:us-west-2:123456789012:variantStore/my_var_store",
    "storeSizeBytes": 0,
    "tags": {},
    "updateTime": "2022-11-23T22:09:24.931711Z"
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [GetVariantStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/get-variant-store.html) in *AWS CLI Command Reference*.
