---
title: "HealthOmics examples using AWS CLI: start-reference-import-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: start-reference-import-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-24.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-26.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: start-reference-import-job.

## start-reference-import-job

<a name="omics_StartReferenceImportJob_cli_topic"></a>

The following code example shows how to use start-reference-import-job.

AWS CLI
To import a reference genome
The following start-reference-import-job example imports a reference genome from Amazon S3.

```
aws omics start-reference-import-job \
    --reference-store-id {{1234567890}} \
    --role-arn {{arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ}} \
    --sources {{sourceFile=s3://amzn-s3-demo-bucket/Homo_sapiens_assembly38.fasta,name=assembly-38}}
```
Output:

```
{
    "creationTime": "2022-11-22T22:25:41.124Z",
    "id": "1234567890",
    "referenceStoreId": "1234567890",
    "roleArn": "arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ",
    "status": "SUBMITTED"
}
```
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/sequence-stores.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [StartReferenceImportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/start-reference-import-job.html) in *AWS CLI Command Reference*.

## start-run

<a name="omics_StartRun_cli_topic"></a>

The following code example shows how to use start-run.

AWS CLI
Example 1: To run a workflow
The following start-run example runs a workflow with ID 1234567.

```
aws omics start-run \
    --workflow-id {{1234567}} \
    --role-arn {{arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ}} \
    --name '{{cram-to-bam}}' \
    --output-uri {{s3://amzn-s3-demo-bucket/workflow-output/}} \
    --run-group-id {{1234567}} \
    --priority {{1}} \
    --storage-capacity {{10}} \
    --log-level {{ALL}} \
    --parameters {{file://workflow-inputs.json}}
```
Contents of workflow-inputs.json:

```
{
    "sample_name": "NA12878",
    "input_cram": "s3://amzn-s3-demo-bucket/NA12878.cram",
    "ref_dict": "s3://amzn-s3-demo-bucket/Homo_sapiens_assembly38.dict",
    "ref_fasta": "s3://amzn-s3-demo-bucket/Homo_sapiens_assembly38.fasta",
    "ref_fasta_index": "amzn-s3-demo-bucket/Homo_sapiens_assembly38.fasta.fai"
}
```
Output:

```
{
    "arn": "arn:aws:omics:us-west-2:123456789012:run/1234567",
    "id": "1234567",
    "status": "PENDING",
    "tags": {}
}
```
For more information, see [Starting a run](https://docs.aws.amazon.com/omics/latest/dev/starting-a-run.html) in the *AWS HealthOmics User Guide*.
Example 2: To load source files from Amazon Omics
The following start-run example loads source files from Amazon Omics storage by using service-specific URIs. The workflow-inputs.json file for this example uses Amazon Omics URIs for read set and reference genome sources.

## start-run (cont. 1)

```
{
    "sample_name": "NA12878",
    "input_cram": "omics://123456789012.storage.us-west-2.amazonaws.com/1234567890/readSet/1234567890/source1",
    "ref_dict": "s3://amzn-s3-demo-bucket/Homo_sapiens_assembly38.dict",
    "ref_fasta": "omics://123456789012.storage.us-west-2.amazonaws.com/1234567890/reference/1234567890",
    "ref_fasta_index": "omics://123456789012.storage.us-west-2.amazonaws.com/1234567890/reference/1234567890/index"
}
```
+  For API details, see [StartRun](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/start-run.html) in *AWS CLI Command Reference*.
