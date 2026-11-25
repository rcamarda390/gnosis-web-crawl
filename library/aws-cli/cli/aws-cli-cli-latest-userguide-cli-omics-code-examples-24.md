---
title: "HealthOmics examples using AWS CLI: start-read-set-activation-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: start-read-set-activation-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-25.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: start-read-set-activation-job.

## start-read-set-activation-job

<a name="omics_StartReadSetActivationJob_cli_topic"></a>

The following code example shows how to use start-read-set-activation-job.

AWS CLI
To activate an archived read set
The following start-read-set-activation-job example activates two read sets.

```
aws omics start-read-set-activation-job \
    --sequence-store-id {{1234567890}} \
    --sources {{readSetId=1234567890}} {{readSetId=1234567890}}
```
Output:

```
{
    "creationTime": "2022-12-06T22:35:10.100Z",
    "id": "1234567890",
    "sequenceStoreId": "1234567890",
    "status": "SUBMITTED"
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [StartReadSetActivationJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/start-read-set-activation-job.html) in *AWS CLI Command Reference*.

## start-read-set-export-job

<a name="omics_StartReadSetExportJob_cli_topic"></a>

The following code example shows how to use start-read-set-export-job.

AWS CLI
To export a read set
The following start-read-set-export-job example exports two read sets to Amazon S3.

```
aws omics start-read-set-export-job \
    --sequence-store-id {{1234567890}} \
    --sources {{readSetId=1234567890}} {{readSetId=1234567890}} \
    --role-arn {{arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ}} \
    --destination {{s3://amzn-s3-demo-bucket/read-set-export/}}
```
Output:

```
{
    "creationTime": "2022-12-06T22:37:18.612Z",
    "destination": "s3://amzn-s3-demo-bucket/read-set-export/",
    "id": "1234567890",
    "sequenceStoreId": "1234567890",
    "status": "SUBMITTED"
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [StartReadSetExportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/start-read-set-export-job.html) in *AWS CLI Command Reference*.

## start-read-set-import-job

<a name="omics_StartReadSetImportJob_cli_topic"></a>

The following code example shows how to use start-read-set-import-job.

AWS CLI
To import a read set
The following start-read-set-import-job example imports a read set.

```
aws omics start-read-set-import-job \
    --sequence-store-id {{1234567890}} \
    --role-arn {{arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ}} \
    --sources {{file://readset-sources.json}}
```
Contents of readset-sources.json:

```
[
    {
        "sourceFiles":
        {
            "source1": "s3://amzn-s3-demo-bucket/HG00100.chrom20.ILLUMINA.bwa.GBR.low_coverage.20101123.bam"
        },
        "sourceFileType": "BAM",
        "subjectId": "bam-subject",
        "sampleId": "bam-sample",
        "referenceArn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890",
        "name": "HG00100"
    }
]
```
Output:

```
{
    "creationTime": "2022-11-23T01:36:38.158Z",
    "id": "1234567890",
    "roleArn": "arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ",
    "sequenceStoreId": "1234567890",
    "status": "SUBMITTED"
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [StartReadSetImportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/start-read-set-import-job.html) in *AWS CLI Command Reference*.
