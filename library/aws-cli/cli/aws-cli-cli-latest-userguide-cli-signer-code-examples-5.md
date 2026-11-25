---
title: "Signer examples using AWS CLI: list-signing-profiles"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_signer_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Signer examples using AWS CLI: list-signing-profiles."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-signer-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-signer-code-examples-4.md
---

# Signer examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_signer_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Signer examples using AWS CLI: list-signing-profiles.

## list-signing-profiles

<a name="signer_ListSigningProfiles_cli_topic"></a>

The following code example shows how to use list-signing-profiles.

AWS CLI
To list all signing profiles
The following list-signing-profiles example displays details about all signing profiles for the account.

```
aws signer list-signing-profiles
```
Output:

```
{
    "profiles": [
        {
            "platformId": "AmazonFreeRTOS-TI-CC3220SF",
            "profileName": "MyProfile4",
            "status": "Active",
            "signingMaterial": {
                "certificateArn": "arn:aws:acm:us-west-2:123456789012:certificate/6a55389b-306b-4e8c-a95c-0123456789abc"
            }
        },
        {
            "platformId": "AWSIoTDeviceManagement-SHA256-ECDSA",
            "profileName": "MyProfile5",
            "status": "Active",
            "signingMaterial": {
                "certificateArn": "arn:aws:acm:us-west-2:123456789012:certificate/6a55389b-306b-4e8c-a95c-0123456789abc"
            }
        }
    ]
}
```
For more information, see [Create a Signer signing profile](https://docs.aws.amazon.com/signer/latest/developerguide/signing-profiles.html) in the *AWS Signer Developer Guide*.
+  For API details, see [ListSigningProfiles](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/signer/list-signing-profiles.html) in *AWS CLI Command Reference*.

## put-signing-profile

<a name="signer_PutSigningProfile_cli_topic"></a>

The following code example shows how to use put-signing-profile.

AWS CLI
To create a signing profile
The following put-signing-profile example creates a signing profile using the specified certificate and platform.

```
aws signer put-signing-profile \
    --profile-name {{MyProfile6}} \
    --signing-material {{certificateArn=arn:aws:acm:us-west-2:123456789012:certificate/6a55389b-306b-4e8c-a95c-0123456789abc}} \
    --platform-id {{AmazonFreeRTOS-TI-CC3220SF}}
```
Output:

```
{
    "arn": "arn:aws:signer:us-west-2:123456789012:/signing-profiles/MyProfile6"
}
```
For more information, see [Create a Signer signing profile](https://docs.aws.amazon.com/signer/latest/developerguide/signing-profiles.html) in the *AWS Signer Developer Guide*.
+  For API details, see [PutSigningProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/signer/put-signing-profile.html) in *AWS CLI Command Reference*.

## start-signing-job

<a name="signer_StartSigningJob_cli_topic"></a>

The following code example shows how to use start-signing-job.

AWS CLI
To start a signing job
The following start-signing-job example starts a signing job on the code found at the specified source. It uses the specified profile to do the signing and places the signed code in the specified destination. The output is the ID of the signing job.

```
aws signer start-signing-job \
    --source '{{s3={bucketName=signer-source,key=MyCode.rb,version=PNyFaUTgsQh5ZdMCcoCe6pT1gOpgB_M4}}}' \
    --destination '{{s3={bucketName=signer-destination,prefix=signed-}}}' \
    --profile-name {{MyProfile7}}
```
Output:

```
{
    "jobId": "2065c468-73e2-4385-a6c9-0123456789abc"
}
```
For more information, see [Create a signing job for IoT in AWS Signer](https://docs.aws.amazon.com/signer/latest/developerguide/signing-jobs-iot.html) in the *AWS Signer Developer Guide*.
+  For API details, see [StartSigningJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/signer/start-signing-job.html) in *AWS CLI Command Reference*.
