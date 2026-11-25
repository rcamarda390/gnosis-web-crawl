---
title: "AWS IoT examples using AWS CLI: associate-targets-with-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS IoT examples using AWS CLI: associate-targets-with-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iot-code-examples-3.md
---

# AWS IoT examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iot_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS IoT examples using AWS CLI: associate-targets-with-job.

## associate-targets-with-job

<a name="iot_AssociateTargetsWithJob_cli_topic"></a>

The following code example shows how to use associate-targets-with-job.

AWS CLI
To associate a thing group with a continuous job
The following associate-targets-with-job example associates the specified thing group with the specified continuous job.

```
aws iot associate-targets-with-job \
    --targets {{"arn:aws:iot:us-west-2:123456789012:thinggroup/LightBulbs"}} \
    --job-id {{"example-job-04"}}
```
Output:

```
{
    "jobArn": "arn:aws:iot:us-west-2:123456789012:job/example-job-04",
    "jobId": "example-job-04",
    "description": "example continuous job"
}
```
For more information, see [Creating and Managing Jobs (CLI)](https://docs.aws.amazon.com/iot/latest/developerguide/manage-job-cli.html) in the *AWS IoT Developer Guide*.
+  For API details, see [AssociateTargetsWithJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/associate-targets-with-job.html) in *AWS CLI Command Reference*.

## attach-policy

<a name="iot_AttachPolicy_cli_topic"></a>

The following code example shows how to use attach-policy.

AWS CLI
Example 1: To attach a policy to a thing group
The following attach-policy example attaches the specified policy to a thing group identified by its ARN.

```
aws iot attach-policy \
    --target {{"arn:aws:iot:us-west-2:123456789012:thinggroup/LightBulbs"}} \
    --policy-name {{"UpdateDeviceCertPolicy"}}
```
This command produces no output.
For more information, see [Thing Groups](https://docs.aws.amazon.com/iot/latest/developerguide/thing-groups.html) in the *AWS IoT Developers Guide*.
Example 2: To attach a policy to a certificate
The following attach-policy example attaches the policy UpdateDeviceCertPolicy to the principal specified by a certificate.

```
aws iot attach-policy \
    --policy-name {{UpdateDeviceCertPolicy}} \
    --target {{"arn:aws:iot:us-west-2:123456789012:cert/4f0ba725787aa94d67d2fca420eca022242532e8b3c58e7465c7778b443fd65e"}}
```
This command produces no output.
For more information, see [Attach an AWS IoT Policy to a Device Certificate](https://docs.aws.amazon.com/iot/latest/developerguide/attach-policy-to-certificate.html) in the *AWS IoT Developers Guide*.
+  For API details, see [AttachPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/attach-policy.html) in *AWS CLI Command Reference*.

## attach-security-profile

<a name="iot_AttachSecurityProfile_cli_topic"></a>

The following code example shows how to use attach-security-profile.

AWS CLI
To associate a security profile with all unregistered devices
The following attach-security-profile example associates the AWS IoT Device Defender security profile named Testprofile with all unregistered devices in the us-west-2 region for this AWS account.

```
aws iot attach-security-profile \
    --security-profile-name {{Testprofile}} \
    --security-profile-target-arn {{"arn:aws:iot:us-west-2:123456789012:all/unregistered-things"}}
```
This command produces no output.
For more information, see [Detect Commands](https://docs.aws.amazon.com/iot/latest/developerguide/DetectCommands.html) in the *AWS IoT Developer Guide*.
+  For API details, see [AttachSecurityProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iot/attach-security-profile.html) in *AWS CLI Command Reference*.
