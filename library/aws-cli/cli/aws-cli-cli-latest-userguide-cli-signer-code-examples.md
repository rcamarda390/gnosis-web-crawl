---
title: "Signer examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_signer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Signer examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-signer-code-examples-2.md
---

# Signer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_signer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Signer examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Signer.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## cancel-signing-profile

<a name="signer_CancelSigningProfile_cli_topic"></a>

The following code example shows how to use cancel-signing-profile.

AWS CLI
To delete a signing profile
The following cancel-signing-profile example removes an existing signing profile from AWS Signer.

```
aws signer cancel-signing-profile \
    --profile-name {{MyProfile1}}
```
This command produces no output.
For more information, see [Create a Signer signing profile](https://docs.aws.amazon.com/signer/latest/developerguide/signing-profiles.html) in the *AWS Signer Developer Guide*.
+  For API details, see [CancelSigningProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/signer/cancel-signing-profile.html) in *AWS CLI Command Reference*.

## describe-signing-job

<a name="signer_DescribeSigningJob_cli_topic"></a>

The following code example shows how to use describe-signing-job.

AWS CLI
To display details about a signing job
The following describe-signing-job example displays details about the specified signing job.

```
aws signer describe-signing-job \
    --job-id {{2065c468-73e2-4385-a6c9-0123456789abc}}
```
Output:

```
{
    "status": "Succeeded",
    "completedAt": 1568412037,
    "platformId": "AmazonFreeRTOS-Default",
    "signingMaterial": {
        "certificateArn": "arn:aws:acm:us-west-2:123456789012:certificate/6a55389b-306b-4e8c-a95c-0123456789abc"
    },
    "statusReason": "Signing Succeeded",
    "jobId": "2065c468-73e2-4385-a6c9-0123456789abc",
    "source": {
        "s3": {
            "version": "PNyFaUTgsQh5ZdMCcoCe6pT1gOpgB_M4",
            "bucketName": "signer-source",
            "key": "MyCode.rb"
        }
    },
    "profileName": "MyProfile2",
    "signedObject": {
        "s3": {
            "bucketName": "signer-destination",
            "key": "signed-2065c468-73e2-4385-a6c9-0123456789abc"
        }
    },
    "requestedBy": "arn:aws:iam::123456789012:user/maria",
    "createdAt": 1568412036
}
```
For more information, see [Create a signing job for IoT in AWS Signer](https://docs.aws.amazon.com/signer/latest/developerguide/signing-jobs-iot.html) in the *AWS Signer Developer Guide*.
+  For API details, see [DescribeSigningJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/signer/describe-signing-job.html) in *AWS CLI Command Reference*.
