---
title: "HealthOmics examples using AWS CLI: start-variant-import-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthOmics examples using AWS CLI: start-variant-import-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-omics-code-examples-27.md
---

# HealthOmics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_omics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthOmics examples using AWS CLI: start-variant-import-job.

## start-variant-import-job

<a name="omics_StartVariantImportJob_cli_topic"></a>

The following code example shows how to use start-variant-import-job.

AWS CLI
To import a variant file
The following start-variant-import-job example imports a VCF format variant file.

```
aws omics start-variant-import-job \
    --destination-name {{my_var_store}} \
    --no-run-left-normalization  \
    --role-arn {{arn:aws:iam::123456789012:role/omics-service-role-serviceRole-W8O1XMPL7QZ}} \
    --items {{source=s3://amzn-s3-demo-bucket/Homo_sapiens_assembly38.known_indels.vcf.gz}}
```
Output:

```
{
    "jobId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [StartVariantImportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/start-variant-import-job.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="omics_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a resource
The following tag-resource example adds a department tag to a workflow with id 1234567.

```
aws omics tag-resource \
    --resource-arn {{arn:aws:omics:us-west-2:123456789012:workflow/1234567}} \
    --tags {{department=analytics}}
```
This command produces no output.
For more information, see [Tagging resources in HealthOmics](https://docs.aws.amazon.com/omics/latest/dev/tagging.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="omics_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove a tag from a resource
The following untag-resource example removes the department tag from a workflow.

```
aws omics untag-resource \
    --resource-arn {{arn:aws:omics:us-west-2:123456789012:workflow/1234567}} \
    --tag-keys {{department}}
```
This command produces no output.
For more information, see [Omics Storage](https://docs.aws.amazon.com/omics/latest/dev/tagging.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/untag-resource.html) in *AWS CLI Command Reference*.

## update-annotation-store

<a name="omics_UpdateAnnotationStore_cli_topic"></a>

The following code example shows how to use update-annotation-store.

AWS CLI
To update an annotation store
The following update-annotation-store example updates the description of an annotation store named my_vcf_store.

```
aws omics update-annotation-store \
    --name {{my_vcf_store}} \
    --description {{"VCF annotation store"}}
```
Output:

```
{
    "creationTime": "2022-12-05T18:00:56.101860Z",
    "description": "VCF annotation store",
    "id": "bd6axmpl2444",
    "name": "my_vcf_store",
    "reference": {
        "referenceArn": "arn:aws:omics:us-west-2:123456789012:referenceStore/1234567890/reference/1234567890"
    },
    "status": "ACTIVE",
    "storeFormat": "VCF",
    "updateTime": "2022-12-05T18:13:16.100051Z"
}
```
For more information, see [Omics Analytics](https://docs.aws.amazon.com/omics/latest/dev/omics-analytics.html) in the *Amazon Omics Developer Guide*.
+  For API details, see [UpdateAnnotationStore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/omics/update-annotation-store.html) in *AWS CLI Command Reference*.
