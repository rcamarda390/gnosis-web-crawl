---
title: "HealthOmics examples using AWS CLI: get-read-set-activation-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: get-read-set-activation-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-10.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: get-read-set-activation-job.

## get-read-set-activation-job

<a name="omics_GetReadSetActivationJob_cli_topic"></a>

The following code example shows how to use get-read-set-activation-job.

AWS CLI
To view a read set activation job
The following get-read-set-activation-job example gets details about a read set activation job.

```
aws omics get-read-set-activation-job \
    --sequence-store-id {{1234567890}} \
    --id {{1234567890}}
```
Output:

```
{
    "completionTime": "2022-12-06T22:33:42.828Z",
    "creationTime": "2022-12-06T22:32:45.213Z",
    "id": "1234567890",
    "sequenceStoreId": "1234567890",
    "sources": [
        {
            "readSetId": "1234567890",
            "status": "FINISHED",
            "statusMessage": "No activation needed as read set is already in ACTIVATING or ACTIVE state."
        }
    ],
    "status": "COMPLETED",
    "statusMessage": "The job completed successfully."
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [GetReadSetActivationJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/get-read-set-activation-job.html) in *AWS CLI Command Reference*.

## get-read-set-export-job

<a name="omics_GetReadSetExportJob_cli_topic"></a>

The following code example shows how to use get-read-set-export-job.

AWS CLI
To view a read set export job
The following get-read-set-export-job example gets details about a read set export job.

```
aws omics get-read-set-export-job \
    --sequence-store-id {{1234567890}} \
    --id {{1234567890}}
```
Output:

```
{
    "completionTime": "2022-12-06T22:39:14.491Z",
    "creationTime": "2022-12-06T22:37:18.612Z",
    "destination": "s3://amzn-s3-demo-bucket/read-set-export/",
    "id": "1234567890",
    "sequenceStoreId": "1234567890",
    "status": "COMPLETED",
    "statusMessage": "The job is submitted and will start soon."
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [GetReadSetExportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/get-read-set-export-job.html) in *AWS CLI Command Reference*.

## get-read-set-import-job

<a name="omics_GetReadSetImportJob_cli_topic"></a>

The following code example shows how to use get-read-set-import-job.

AWS CLI
To view a read set import job
The following get-read-set-import-job example gets details about a read set import job.

```
aws omics get-read-set-import-job \
    --sequence-store-id {{1234567890}} \
    --id {{1234567890}}
```
Output:
