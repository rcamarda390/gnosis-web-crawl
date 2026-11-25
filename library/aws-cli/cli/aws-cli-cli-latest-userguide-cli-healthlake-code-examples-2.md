---
title: "HealthLake examples using AWS CLI: delete-fhir-datastore"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_healthlake_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use HealthLake examples using AWS CLI: delete-fhir-datastore."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-healthlake-code-examples-3.md
---

# HealthLake examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_healthlake_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use HealthLake examples using AWS CLI: delete-fhir-datastore.

## delete-fhir-datastore

<a name="healthlake_DeleteFHIRDatastore_cli_topic"></a>

The following code example shows how to use delete-fhir-datastore.

AWS CLI
To delete a FHIR data store
The following delete-fhir-datastore example demonstrates how to delete a data store and all of its contents in AWS HealthLake.

```
aws healthlake delete-fhir-datastore \
    --datastore-id {{a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6}}
```
Output:

```
{
    "DatastoreEndpoint": "https://healthlake.us-west-2.amazonaws.com/datastore/a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6/r4/",
    "DatastoreArn": "arn:aws:healthlake:us-west-2:123456789012:datastore/a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6",
    "DatastoreStatus": "DELETING",
    "DatastoreId": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6"
}
```
For more information, see [Deleting a HealthLake data store](https://docs.aws.amazon.com/healthlake/latest/devguide/managing-data-stores-delete.html) in the *AWS HealthLake Developer Guide*.
+  For API details, see [DeleteFHIRDatastore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/delete-fhir-datastore.html) in *AWS CLI Command Reference*.

## describe-fhir-datastore

<a name="healthlake_DescribeFHIRDatastore_cli_topic"></a>

The following code example shows how to use describe-fhir-datastore.

AWS CLI
To describe a FHIR data store
The following describe-fhir-datastore example demonstrates how to find the properties of a data store in AWS HealthLake.

```
aws healthlake describe-fhir-datastore \
    --datastore-id {{"1f2f459836ac6c513ce899f9e4f66a59"}}
```
Output:

```
{
    "DatastoreProperties": {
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
}
```
For more information, see [Getting HealthLake data store properties](https://docs.aws.amazon.com/healthlake/latest/devguide/managing-data-stores-describe.html) in the *AWS HealthLake Developer Guide*.
+  For API details, see [DescribeFHIRDatastore](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/healthlake/describe-fhir-datastore.html) in *AWS CLI Command Reference*.
