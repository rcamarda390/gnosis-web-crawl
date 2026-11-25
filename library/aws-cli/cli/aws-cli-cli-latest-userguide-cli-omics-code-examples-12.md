---
title: "HealthOmics examples using AWS CLI: get-reference-metadata"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: get-reference-metadata."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-13.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: get-reference-metadata.

## get-reference-metadata

<a name="omics_GetReferenceMetadata_cli_topic"></a>

The following code example shows how to use get-reference-metadata.

AWS CLI
To view a reference
The following get-reference-metadata example gets details about a reference.

```
aws omics get-reference-metadata \
    --reference-store-id {{1234567890}} \
    --id {{1234567890}}
```
Output:

```
{
    "arn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890",
    "creationTime": "2022-11-22T22:27:09.033Z",
    "files": {
        "index": {
            "contentLength": 160928,
            "partSize": 104857600,
            "totalParts": 1
        },
        "source": {
            "contentLength": 3249912778,
            "partSize": 104857600,
            "totalParts": 31
        }
    },
    "id": "1234567890",
    "md5": "7ff134953dcca8c8997453bbb80b6b5e",
    "name": "assembly-38",
    "referenceStoreId": "1234567890",
    "status": "ACTIVE",
    "updateTime": "2022-11-22T22:27:09.033Z"
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [GetReferenceMetadata](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/get-reference-metadata.html) in *AWS CLI Command Reference*.

## get-reference-store

<a name="omics_GetReferenceStore_cli_topic"></a>

The following code example shows how to use get-reference-store.

AWS CLI
To view a reference store
The following get-reference-store example gets details about a reference store.

```
aws omics get-reference-store \
    --id {{1234567890}}
```
Output:

```
{
    "arn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890",
    "creationTime": "2022-09-23T23:27:20.364Z",
    "id": "1234567890",
    "name": "my-rstore-0"
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [GetReferenceStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/get-reference-store.html) in *AWS CLI Command Reference*.

## get-reference

<a name="omics_GetReference_cli_topic"></a>

The following code example shows how to use get-reference.

AWS CLI
To download a genome reference
The following get-reference example downloads part 1 of a genome as hg38.1.fa.

```
aws omics get-reference \
    --reference-store-id {{1234567890}} \
    --id {{1234567890}} \
    --part-number {{1}} {{hg38.1.fa}}
```
This command produces no output.
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [GetReference](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/get-reference.html) in *AWS CLI Command Reference*.

## get-run-group

<a name="omics_GetRunGroup_cli_topic"></a>

The following code example shows how to use get-run-group.

AWS CLI
To view a run group
The following get-run-group example gets details about a run group.

```
aws omics get-run-group \
    --id {{1234567}}
```
Output:

```
{
    "arn": "arn:aws:omics:us-west-2:123456789012:runGroup/1234567",
    "creationTime": "2022-12-01T00:58:42.915219Z",
    "id": "1234567",
    "maxCpus": 20,
    "maxDuration": 600,
    "name": "cram-convert",
    "tags": {}
}
```
For more information, see [Creating run groups](https://docs.aws.amazon.com/omics/latest/dev/creating-run-groups.html) in the *AWS HealthOmics User Guide*.
+  For API details, see [GetRunGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/get-run-group.html) in *AWS CLI Command Reference*.
