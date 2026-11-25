---
title: "HealthLake examples using AWS CLI: list-fhir-import-jobs (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_healthlake_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthLake examples using AWS CLI: list-fhir-import-jobs (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples-6.md
---

# HealthLake examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_healthlake_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthLake examples using AWS CLI: list-fhir-import-jobs (cont. 1).

## list-fhir-import-jobs (cont. 1)

```
{
    "ImportJobPropertiesList": [
        {
            "JobId": "c0fddbf76f238297632d4aebdbfc9ddf",
            "JobStatus": "COMPLETED",
            "SubmitTime": "2024-11-20T10:08:46.813000-05:00",
            "EndTime": "2024-11-20T10:10:09.093000-05:00",
            "DatastoreId": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6",
            "InputDataConfig": {
                "S3Uri": "s3://amzn-s3-demo-bucket/healthlake/"
            },
            "JobOutputDataConfig": {
                "S3Configuration": {
                    "S3Uri": "s3://amzn-s3-demo-bucket/import/6407b9ae4c2def3cb6f1a46a0c599ec0-FHIR_IMPORT-c0fddbf76f238297632d4aebdbfc9ddf/",
                    "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
                }
            },
            "JobProgressReport": {
                "TotalNumberOfScannedFiles": 1,
                "TotalSizeOfScannedFilesInMB": 0.001798,
                "TotalNumberOfImportedFiles": 1,
                "TotalNumberOfResourcesScanned": 1,
                "TotalNumberOfResourcesImported": 1,
                "TotalNumberOfResourcesWithCustomerError": 0,
                "TotalNumberOfFilesReadWithCustomerError": 0,
                "Throughput": 0.0
            },
            "DataAccessRoleArn": "arn:aws:iam::123456789012:role/HealthLakeDataAccessRole"
        }
    ]
}
```
For more information, see [Listing FHIR import jobs](https://docs.aws.amazon.com/healthlake/latest/devguide/importing-fhir-data-list.html) in the *AWS HealthLake Developer Guide*.
+  For API details, see [ListFHIRImportJobs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/list-fhir-import-jobs.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="healthlake_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags for a data store
The following list-tags-for-resource example lists the tags associated with the specified data store.

```
aws healthlake list-tags-for-resource \
    --resource-arn {{"arn:aws:healthlake:us-west-2:123456789012:datastore/fhir/0725c83f4307f263e16fd56b6d8ebdbe"}}
```
Output:

```
{
    "Tags": [
        {
            "Key": "key",
            "Value": "value"
        },
        {
            "Key": "key1",
            "Value": "value1"
        }
    ]
}
```
For more information, see [Tagging HealthLake data stores](https://docs.aws.amazon.com/healthlake/latest/devguide/managing-data-stores-tagging.html) in the *AWS HealthLake Developer Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## start-fhir-export-job

<a name="healthlake_StartFHIRExportJob_cli_topic"></a>

The following code example shows how to use start-fhir-export-job.

AWS CLI
To start a FHIR export job
The following start-fhir-export-job example shows how to start a FHIR export job using AWS HealthLake.

```
aws healthlake start-fhir-export-job \
    --output-data-config '{{{"S3Configuration": {"S3Uri":"s3://amzn-s3-demo-bucket/healthlake/","KmsKeyId":"arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}}}' \
    --datastore-id {{a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6}} \
    --data-access-role-arn {{arn:aws:iam::123456789012:role/HealthLakeDataAccessRole}}
```
Output:

```
{
    "DatastoreId": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6",
    "JobStatus": "SUBMITTED",
    "JobId": "9b9a51943afaedd0a8c0c26c49135a31"
}
```
For more information, see [Exporting files from a FHIR data store](https://docs.aws.amazon.com/healthlake/latest/devguide/export-datastore.html) in the *AWS HealthLake Developer Guide*.
+  For API details, see [StartFHIRExportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/start-fhir-export-job.html) in *AWS CLI Command Reference*.
