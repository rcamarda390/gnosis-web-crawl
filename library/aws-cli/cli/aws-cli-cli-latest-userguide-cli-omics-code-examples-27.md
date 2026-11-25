---
title: "HealthOmics examples using AWS CLI: update-run-group"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: update-run-group."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-26.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: update-run-group.

## update-run-group

<a name="omics_UpdateRunGroup_cli_topic"></a>

The following code example shows how to use update-run-group.

AWS CLI
To update a run group
The following update-run-group example updates the settings of a run group with id 1234567.

```
aws omics update-run-group \
    --id {{1234567}} \
    --max-cpus {{10}}
```
This command produces no output.
For more information, see [Using HealthOmics run groups](https://docs.aws.amazon.com/omics/latest/dev/creating-run-groups.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [UpdateRunGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/update-run-group.html) in *AWS CLI Command Reference*.

## update-variant-store

<a name="omics_UpdateVariantStore_cli_topic"></a>

The following code example shows how to use update-variant-store.

AWS CLI
To update a variant store
The following update-variant-store example updates the description of a variant store named my_var_store.

```
aws omics update-variant-store \
    --name {{my_var_store}} \
    --description {{"variant store"}}
```
Output:

```
{
    "creationTime": "2022-11-23T22:09:07.534499Z",
    "description": "variant store",
    "id": "02dexmplcfdd",
    "name": "my_var_store",
    "reference": {
        "referenceArn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890"
    },
    "status": "ACTIVE",
    "updateTime": "2022-12-05T18:23:37.686402Z"
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [UpdateVariantStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/update-variant-store.html) in *AWS CLI Command Reference*.

## update-workflow

<a name="omics_UpdateWorkflow_cli_topic"></a>

The following code example shows how to use update-workflow.

AWS CLI
To update a workflow
The following update-workflow example updates the description of a workflow with ID 1234567.

```
aws omics update-workflow \
    --id {{1234567}} \
    --description {{"copy workflow"}}
```
This command produces no output.
For more information, see [Creating or updating a workflow](https://docs.aws.amazon.com/omics/latest/dev/creating-private-workflows.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [UpdateWorkflow](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/update-workflow.html) in *AWS CLI Command Reference*.

## upload-read-set-part

<a name="omics_UploadReadSetPart_cli_topic"></a>

The following code example shows how to use upload-read-set-part.

AWS CLI
To upload a read set part.
The following upload-read-set-part example uploads a specified part of a read set.

```
aws omics upload-read-set-part \
    --sequence-store-id {{0123456789}} \
    --upload-id {{1122334455}} \
    --part-source {{SOURCE1}} \
    --part-number {{1}} \
    --payload {{/path/to/file/read_1_part_1.fastq.gz}}
```
Output:

```
{
    "checksum": "984979b9928ae8d8622286c4a9cd8e99d964a22d59ed0f5722e1733eb280e635"
}
```
For more information, see [Direct upload to a sequence store](https://docs.aws.amazon.com/omics/latest/dev/synchronous-uploads.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [UploadReadSetPart](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/upload-read-set-part.html) in *AWS CLI Command Reference*.
