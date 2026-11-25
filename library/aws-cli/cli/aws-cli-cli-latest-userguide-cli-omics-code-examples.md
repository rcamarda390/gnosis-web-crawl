---
title: "HealthOmics examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-2.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with HealthOmics.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## abort-multipart-read-set-upload

<a name="omics_AbortMultipartReadSetUpload_cli_topic"></a>

The following code example shows how to use abort-multipart-read-set-upload.

AWS CLI
To stop a multipart read set upload
The following abort-multipart-read-set-upload example stops a multipart read set upload into your HealthOmics sequence store.

```
aws omics abort-multipart-read-set-upload \
    --sequence-store-id {{0123456789}} \
    --upload-id {{1122334455}}
```
This command produces no output.
For more information, see [Direct upload to a sequence store](https://docs.aws.amazon.com/omics/latest/dev/synchronous-uploads.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [AbortMultipartReadSetUpload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/abort-multipart-read-set-upload.html) in *AWS CLI Command Reference*.

## accept-share

<a name="omics_AcceptShare_cli_topic"></a>

The following code example shows how to use accept-share.

AWS CLI
To accept a share of analytics store data
The following accept-share example accepts a share of HealthOmics analytics store data.

```
aws omics accept-share \
    --share-id {{"495c21bedc889d07d0ab69d710a6841e-dd75ab7a1a9c384fa848b5bd8e5a7e0a"}}
```
Output:

```
{
    "status": "ACTIVATING"
}
```
For more information, see [Cross-account sharing](https://docs.aws.amazon.com/omics/latest/dev/cross-account-sharing.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [AcceptShare](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/accept-share.html) in *AWS CLI Command Reference*.

## batch-delete-read-set

<a name="omics_BatchDeleteReadSet_cli_topic"></a>

The following code example shows how to use batch-delete-read-set.

AWS CLI
To delete multiple read sets
The following batch-delete-read-set example deletes two read sets.

```
aws omics batch-delete-read-set \
    --sequence-store-id {{1234567890}} \
    --ids {{1234567890}} {{0123456789}}
```
If there is an error deleting any of the specified read sets, the service returns an error list.
Output:

```
{
    "errors": [
        {
            "code": "",
            "id": "0123456789",
            "message": "The specified readset does not exist."
        }
    ]
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [BatchDeleteReadSet](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/batch-delete-read-set.html) in *AWS CLI Command Reference*.

## cancel-annotation-import-job

<a name="omics_CancelAnnotationImportJob_cli_topic"></a>

The following code example shows how to use cancel-annotation-import-job.

AWS CLI
To cancel an annotation import job
The following cancel-annotation-import-job example cancels an annotation import job with ID a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.

```
aws omics cancel-annotation-import-job \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [CancelAnnotationImportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/cancel-annotation-import-job.html) in *AWS CLI Command Reference*.
