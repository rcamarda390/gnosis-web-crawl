---
title: "HealthOmics examples using AWS CLI: list-shares"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: list-shares."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-21.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-23.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: list-shares.

## list-shares

<a name="omics_ListShares_cli_topic"></a>

The following code example shows how to use list-shares.

AWS CLI
To list the available shares of a HealthOmics analytics data
The following list-shares example lists all shares that have been created for a resource-owner.

```
aws omics list-shares \
    --resource-owner {{SELF}}
```
Output:

```
{
    "shares": [
        {
            "shareId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "shareName": "myShare",
            "resourceArn": "arn:aws:omics:us-west-2:123456789111:variantStore/store_1",
            "principalSubscriber": "123456789012",
            "ownerId": "123456789111",
            "status": "PENDING"
        },
        {
            "shareId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "shareName": "myShare3456",
            "resourceArn": "arn:aws:omics:us-west-2:123456789111:variantStore/store_2",
            "principalSubscriber": "123456789012",
            "ownerId": "123456789111",
            "status": "ACTIVE"
        },
        {
            "shareId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "shareName": "myShare4",
            "resourceArn": "arn:aws:omics:us-west-2:123456789111:variantStore/store_3",
            "principalSubscriber": "123456789012",
            "ownerId": "123456789111",
            "status": "ACTIVE"
        }
    ]
}
```
For more information, see [Cross-account sharing](https://docs.aws.amazon.com/omics/latest/dev/cross-account-sharing.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [ListShares](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/list-shares.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="omics_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To get a list of tags
The following list-tags-for-resource example gets a list of tags for a workflow with id 1234567.

```
aws omics list-tags-for-resource \
    --resource-arn {{arn:aws:omics:us-west-2:123456789012:workflow/1234567}}
```
Output:

```
{
    "tags": {
        "department": "analytics"
    }
}
```
For more information, see [Tagging resources in HealthOmics](https://docs.aws.amazon.com/omics/latest/dev/tagging.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## list-variant-import-jobs

<a name="omics_ListVariantImportJobs_cli_topic"></a>

The following code example shows how to use list-variant-import-jobs.

AWS CLI
To get a list of variant import jobs
The following list-variant-import-jobs example gets a list of variant import jobs.

```
aws omics list-variant-import-jobs
```
Output:

```
{
    "variantImportJobs": [
        {
            "creationTime": "2022-11-23T22:47:02.514002Z",
            "destinationName": "my_var_store",
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "roleArn": "arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ",
            "runLeftNormalization": false,
            "status": "COMPLETED",
            "updateTime": "2022-11-23T22:49:17.976597Z"
        },
        {
            "creationTime": "2022-11-23T22:42:50.037812Z",
            "destinationName": "my_var_store",
            "id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "roleArn": "arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ",
            "runLeftNormalization": false,
            "status": "COMPLETED",
            "updateTime": "2022-11-23T22:45:26.009880Z"
        }
    ]
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [ListVariantImportJobs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/list-variant-import-jobs.html) in *AWS CLI Command Reference*.
