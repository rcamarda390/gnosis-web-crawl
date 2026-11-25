---
title: "HealthLake examples using AWS CLI: start-fhir-import-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_healthlake_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthLake examples using AWS CLI: start-fhir-import-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples-5.md
---

# HealthLake examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_healthlake_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthLake examples using AWS CLI: start-fhir-import-job.

## start-fhir-import-job

<a name="healthlake_StartFHIRImportJob_cli_topic"></a>

The following code example shows how to use start-fhir-import-job.

AWS CLI
To start a FHIR import job
The following start-fhir-import-job example shows how to start a FHIR import job using AWS HealthLake.

```
aws healthlake start-fhir-import-job \
    --input-data-config S3Uri="s3://amzn-s3-demo-bucket/healthlake/" \
    --job-output-data-config '{{{"S3Configuration": {"S3Uri":"s3://amzn-s3-demo-bucket/healthlake/","KmsKeyId":"arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}}}' \
    --datastore-id {{a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6}} \
    --data-access-role-arn {{"arn:aws:iam::123456789012:role/HealthLakeDataAccessRole"}}
```
Output:

```
{
    "DatastoreId": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6",
    "JobStatus": "SUBMITTED",
    "JobId": "c145fbb27b192af392f8ce6e7838e34f"
}
```
For more information, see [Importing files to a FHIR data store](https://docs.aws.amazon.com/healthlake/latest/devguide/import-datastore.html) in the *AWS HealthLake Developer Guide*.
+  For API details, see [StartFHIRImportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/start-fhir-import-job.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="healthlake_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To add a tag to data store
The following tag-resource example shows how to add a tag to a data store.

```
aws healthlake tag-resource \
    --resource-arn {{"arn:aws:healthlake:us-west-2:123456789012:datastore/fhir/0725c83f4307f263e16fd56b6d8ebdbe"}} \
    --tags '{{[{"Key": "key1", "Value": "value1"}]}}'
```
This command produces no output.
For more information, see [Tagging HealthLake data stores](https://docs.aws.amazon.com/healthlake/latest/devguide/managing-data-stores-tagging.html#tagresource) in the *AWS HealthLake Developer Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="healthlake_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To remove tags from a data store.
The following untag-resource example shows how to remove tags from a data store.

```
aws healthlake untag-resource \
    --resource-arn {{"arn:aws:healthlake:us-west-2:123456789012:datastore/fhir/b91723d65c6fdeb1d26543a49d2ed1fa"}} \
    --tag-keys '{{["key1"]}}'
```
This command produces no output.
For more information, see [Removing tags from a data store](https://docs.aws.amazon.com/healthlake/latest/devguide/remove-tags.html) in the *AWS HealthLake Developer Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/untag-resource.html) in *AWS CLI Command Reference*.
