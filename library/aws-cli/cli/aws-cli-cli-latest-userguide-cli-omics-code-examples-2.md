---
title: "HealthOmics examples using AWS CLI: cancel-run"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: cancel-run."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-3.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: cancel-run.

## cancel-run

<a name="omics_CancelRun_cli_topic"></a>

The following code example shows how to use cancel-run.

AWS CLI
To cancel a run
The following cancel-run example cancels a run with ID 1234567.

```
aws omics cancel-run \
    --id {{1234567}}
```
This command produces no output.
For more information, see [Run lifecycle in a workflow](https://docs.aws.amazon.com/omics/latest/dev/monitoring-runs.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [CancelRun](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/cancel-run.html) in *AWS CLI Command Reference*.

## cancel-variant-import-job

<a name="omics_CancelVariantImportJob_cli_topic"></a>

The following code example shows how to use cancel-variant-import-job.

AWS CLI
To cancel a variant import job
The following cancel-variant-import-job example cancels a variant import job with ID a1b2c3d4-5678-90ab-cdef-EXAMPLE11111.

```
aws omics cancel-variant-import-job \
    --job-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [CancelVariantImportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/cancel-variant-import-job.html) in *AWS CLI Command Reference*.

## complete-multipart-read-set-upload

<a name="omics_CompleteMultipartReadSetUpload_cli_topic"></a>

The following code example shows how to use complete-multipart-read-set-upload.

AWS CLI
To conclude a multipart upload once you have uploaded all of the components.
The following complete-multipart-read-set-upload example concludes a multipart upload into a sequence store once all of the components have been uploaded.

```
aws omics complete-multipart-read-set-upload \
    --sequence-store-id {{0123456789}} \
    --upload-id {{1122334455}} \
    --parts '{{[{"checksum":"gaCBQMe+rpCFZxLpoP6gydBoXaKKDA/Vobh5zBDb4W4=","partNumber":1,"partSource":"SOURCE1"}]}}'
```
Output:

```
{
    "readSetId": "0000000001"
}
```
For more information, see [Direct upload to a sequence store](https://docs.aws.amazon.com/omics/latest/dev/synchronous-uploads.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [CompleteMultipartReadSetUpload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/complete-multipart-read-set-upload.html) in *AWS CLI Command Reference*.

## create-annotation-store-version

<a name="omics_CreateAnnotationStoreVersion_cli_topic"></a>

The following code example shows how to use create-annotation-store-version.

AWS CLI
To create a new version of an annotation store
The following create-annotation-store-version example creates a new version of an annotation store.

```
aws omics create-annotation-store-version \
    --name {{my_annotation_store}} \
    --version-name {{my_version}}
```
Output:

```
{
    "creationTime": "2023-07-21T17:15:49.251040+00:00",
    "id": "3b93cdef69d2",
    "name": "my_annotation_store",
    "status": "CREATING",
    "versionName": "my_version"
}
```
For more information, see [Creating new versions of annotation stores](https://docs.aws.amazon.com/omics/latest/dev/annotation-store-versioning.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [CreateAnnotationStoreVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/create-annotation-store-version.html) in *AWS CLI Command Reference*.
