---
title: "HealthLake examples using AWS CLI: list-fhir-datastores"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_healthlake_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthLake examples using AWS CLI: list-fhir-datastores."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples-5.md
---

# HealthLake examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_healthlake_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthLake examples using AWS CLI: list-fhir-datastores.

## list-fhir-datastores

<a name="healthlake_ListFHIRDatastores_cli_topic"></a>

The following code example shows how to use list-fhir-datastores.

AWS CLI
To list FHIR data stores
The following list-fhir-datastores example shows to how to use the command and how users can filter results based on data store status in AWS HealthLake.

```
aws healthlake list-fhir-datastores \
    --filter {{DatastoreStatus=ACTIVE}}
```
Output:

```
{
    "DatastorePropertiesList": [
    {
        "PreloadDataConfig": {
            "PreloadDataType": "SYNTHEA"
        },
        "SseConfiguration": {
            "KmsEncryptionConfig": {
                "CmkType": "CUSTOMER_MANAGED_KMS_KEY",
                "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            }
        },
        "DatastoreName": "Demo",
        "DatastoreArn": "arn:aws:healthlake:us-west-2:123456789012:datastore/a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6",
        "DatastoreEndpoint": "https://healthlake.us-west-2.amazonaws.com/datastore/a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6/r4/",
        "DatastoreStatus": "ACTIVE",
        "DatastoreTypeVersion": "R4",
        "CreatedAt": 1603761064.881,
        "DatastoreId": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6",
        "IdentityProviderConfiguration": {
            "AuthorizationStrategy": "AWS_AUTH",
            "FineGrainedAuthorizationEnabled": false
        }
    }
    ]
}
```
For more information, see [Listing HealthLake data stores](https://docs.aws.amazon.com/healthlake/latest/devguide/managing-data-stores-list.html) in the *AWS HealthLake Developer Guide*.
+  For API details, see [ListFHIRDatastores](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/list-fhir-datastores.html) in *AWS CLI Command Reference*.

## list-fhir-export-jobs

<a name="healthlake_ListFHIRExportJobs_cli_topic"></a>

The following code example shows how to use list-fhir-export-jobs.

AWS CLI
To list all FHIR export jobs
The following list-fhir-export-jobs example shows how to use the command to view a list of export jobs associated with an account.

```
aws healthlake list-fhir-export-jobs \
    --datastore-id {{a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6}} \
    --submitted-before {{2024-10-13T19:00:00Z}} \
    --submitted-after {{2020-10-13T19:00:00Z}} \
    --job-name {{"FHIR-EXPORT"}} \
    --job-status {{SUBMITTED}} \
    --max-results {{50}}
```
Output:

```
{
    "ExportJobPropertiesList": [
        {
            "OutputDataConfig": {
                "S3Configuration": {
                    "S3Uri": "s3://amzn-s3-demo-bucket/healthlake/",
                    "KmsKeyId": "arn:aws:kms:us-west-2:123456789012:key/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
                }
            },
            "DataAccessRoleArn": "arn:aws:iam::123456789012:role/HealthLakeDataAccessRole",
            "JobStatus": "COMPLETED",
            "JobId": "c145fbb27b192af392f8ce6e7838e34f",
            "JobName": "FHIR-EXPORT",
            "SubmitTime": "2024-11-20T11:31:46.672000-05:00",
            "EndTime": "2024-11-20T11:34:01.636000-05:00",
            "DatastoreId": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6"
        }
    ]
}
```
For more information, see [Listing FHIR export jobs](https://docs.aws.amazon.com/healthlake/latest/devguide/exporting-fhir-data-list.html) in the *AWS HealthLake Developer Guide*.
+  For API details, see [ListFHIRExportJobs](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/list-fhir-export-jobs.html) in *AWS CLI Command Reference*.

## list-fhir-import-jobs

<a name="healthlake_ListFHIRImportJobs_cli_topic"></a>

The following code example shows how to use list-fhir-import-jobs.

AWS CLI
To list all FHIR import jobs
The following list-fhir-import-jobs example shows how to use the command to view a list of all import jobs associated with an account.

```
aws healthlake list-fhir-import-jobs \
    --datastore-id {{a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6}} \
    --submitted-before {{2024-10-13T19:00:00Z}} \
    --submitted-after {{2020-10-13T19:00:00Z}} \
    --job-name {{"FHIR-IMPORT"}} \
    --job-status {{SUBMITTED}} \
    --max-results {{50}}
```
Output:
