---
title: "HealthOmics examples using AWS CLI: create-multipart-read-set-upload"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: create-multipart-read-set-upload."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-5.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: create-multipart-read-set-upload.

## create-multipart-read-set-upload

<a name="omics_CreateMultipartReadSetUpload_cli_topic"></a>

The following code example shows how to use create-multipart-read-set-upload.

AWS CLI
To begin a multipart read set upload.
The following create-multipart-read-set-upload example initiates a multipart read set upload.

```
aws omics create-multipart-read-set-upload \
    --sequence-store-id {{0123456789}} \
    --name {{HG00146}} \
    --source-file-type {{FASTQ}} \
    --subject-id {{mySubject}} \
    --sample-id {{mySample}} \
    --description {{"FASTQ for HG00146"}} \
    --generated-from {{"1000 Genomes"}}
```
Output:

```
{
    "creationTime": "2022-07-13T23:25:20Z",
    "description": "FASTQ for HG00146",
    "generatedFrom": "1000 Genomes",
    "name": "HG00146",
    "sampleId": "mySample",
    "sequenceStoreId": "0123456789",
    "sourceFileType": "FASTQ",
    "subjectId": "mySubject",
    "uploadId": "1122334455"
}
```
For more information, see [Direct upload to a sequence store](https://docs.aws.amazon.com/omics/latest/dev/synchronous-uploads.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [CreateMultipartReadSetUpload](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/create-multipart-read-set-upload.html) in *AWS CLI Command Reference*.

## create-reference-store

<a name="omics_CreateReferenceStore_cli_topic"></a>

The following code example shows how to use create-reference-store.

AWS CLI
To create a reference store
The following create-reference-store example creates a reference store my-ref-store.

```
aws omics create-reference-store \
    --name {{my-ref-store}}
```
Output:

```
{
    "arn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890",
    "creationTime": "2022-11-22T22:13:25.947Z",
    "id": "1234567890",
    "name": "my-ref-store"
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [CreateReferenceStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/create-reference-store.html) in *AWS CLI Command Reference*.

## create-run-group

<a name="omics_CreateRunGroup_cli_topic"></a>

The following code example shows how to use create-run-group.

AWS CLI
To create a run group
The following create-run-group example creates a run group named cram-converter.

```
aws omics create-run-group \
    --name {{cram-converter}} \
    --max-cpus {{20}} \
    --max-gpus {{10}} \
    --max-duration {{600}} \
    --max-runs {{5}}
```
Output:

```
{
    "arn": "arn:aws:omics:us-west-2:123456789012:runGroup/1234567",
    "id": "1234567",
    "tags": {}
}
```
For more information, see [Creating run groups](https://docs.aws.amazon.com/omics/latest/dev/creating-run-groups.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [CreateRunGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/create-run-group.html) in *AWS CLI Command Reference*.

## create-sequence-store

<a name="omics_CreateSequenceStore_cli_topic"></a>

The following code example shows how to use create-sequence-store.

AWS CLI
To create a sequence store
The following create-sequence-store example creates a sequence store.

```
aws omics create-sequence-store \
    --name {{my-seq-store}}
```
Output:

```
{
    "arn": "arn:aws:omics:us-west-2:123456789012:sequenceStore/1234567890",
    "creationTime": "2022-11-23T01:24:33.629Z",
    "id": "1234567890",
    "name": "my-seq-store"
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [CreateSequenceStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/create-sequence-store.html) in *AWS CLI Command Reference*.
