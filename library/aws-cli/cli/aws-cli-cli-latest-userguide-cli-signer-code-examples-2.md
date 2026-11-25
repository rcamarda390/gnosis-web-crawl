---
title: "Signer examples using AWS CLI: get-signing-platform"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_signer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Signer examples using AWS CLI: get-signing-platform."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-signer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-signer-code-examples-3.md
---

# Signer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_signer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Signer examples using AWS CLI: get-signing-platform.

## get-signing-platform

<a name="signer_GetSigningPlatform_cli_topic"></a>

The following code example shows how to use get-signing-platform.

AWS CLI
To display details about a signing platform
The following get-signing-platform example displays details about the specified signing platform.

```
aws signer get-signing-platform \
    --platform-id {{AmazonFreeRTOS-TI-CC3220SF}}
```
Output:

```
{
    "category": "AWS",
    "displayName": "Amazon FreeRTOS SHA1-RSA CC3220SF-Format",
    "target": "SHA1-RSA-TISHA1",
    "platformId": "AmazonFreeRTOS-TI-CC3220SF",
    "signingConfiguration": {
        "encryptionAlgorithmOptions": {
            "defaultValue": "RSA",
            "allowedValues": [
                "RSA"
            ]
        },
        "hashAlgorithmOptions": {
            "defaultValue": "SHA1",
            "allowedValues": [
                "SHA1"
            ]
        }
    },
    "maxSizeInMB": 16,
    "partner": "AmazonFreeRTOS",
    "signingImageFormat": {
        "defaultFormat": "JSONEmbedded",
        "supportedFormats": [
            "JSONEmbedded"
        ]
    }
}
```
For more information, see [Sign Internet of Things (IoT) objects](https://docs.aws.amazon.com/signer/latest/developerguide/iot-workflow.html) in the *AWS Signer Developer Guide*.
+  For API details, see [GetSigningPlatform](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/signer/get-signing-platform.html) in *AWS CLI Command Reference*.

## get-signing-profile

<a name="signer_GetSigningProfile_cli_topic"></a>

The following code example shows how to use get-signing-profile.

AWS CLI
To display details about a signing profile
The following get-signing-profile example displays details about the specified signing profile.

```
aws signer get-signing-profile \
    --profile-name {{MyProfile3}}
```
Output:

```
{
    "platformId": "AmazonFreeRTOS-TI-CC3220SF",
    "profileName": "MyProfile3",
    "status": "Active",
    "signingMaterial": {
        "certificateArn": "arn:aws:acm:us-west-2:123456789012:certificate/6a55389b-306b-4e8c-a95c-0123456789abc"
    }
}
```
For more information, see [Create a Signer signing profile](https://docs.aws.amazon.com/signer/latest/developerguide/signing-profiles.html) in the *AWS Signer Developer Guide*.
+  For API details, see [GetSigningProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/signer/get-signing-profile.html) in *AWS CLI Command Reference*.

## list-signing-jobs

<a name="signer_ListSigningJobs_cli_topic"></a>

The following code example shows how to use list-signing-jobs.

AWS CLI
To list all signing jobs
The following list-signing-jobs example displays details about all signing jobs for the account. In this example, two jobs are returned, one successful, and one failed.

```
aws signer list-signing-jobs
```
Output:
