---
title: "Amazon EC2 examples using AWS CLI: modify-verified-access-trust-provider"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-verified-access-trust-provider."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-280.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-282.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-verified-access-trust-provider.

## modify-verified-access-trust-provider

<a name="ec2_ModifyVerifiedAccessTrustProvider_cli_topic"></a>

The following code example shows how to use modify-verified-access-trust-provider.

AWS CLI
To modify the configuration of a Verified Access trust provider
The following modify-verified-access-trust-provider example adds the specified description to the specified Verified Access trust provider.

```
aws ec2 modify-verified-access-trust-provider \
    --verified-access-trust-provider-id {{vatp-0bb32de759a3e19e7}} \
    --description {{"Testing Verified Access"}}
```
Output:

```
{
    "VerifiedAccessTrustProvider": {
        "VerifiedAccessTrustProviderId": "vatp-0bb32de759a3e19e7",
        "Description": "Testing Verified Access",
        "TrustProviderType": "user",
        "UserTrustProviderType": "iam-identity-center",
        "PolicyReferenceName": "idc",
        "CreationTime": "2023-08-25T19:00:38",
        "LastUpdatedTime": "2023-08-25T19:18:21"
    }
}
```
For more information, see [Trust providers for Verified Access](https://docs.aws.amazon.com/verified-access/latest/ug/trust-providers.html) in the *AWS Verified Access User Guide*.
+  For API details, see [ModifyVerifiedAccessTrustProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-verified-access-trust-provider.html) in *AWS CLI Command Reference*.

## modify-volume-attribute

<a name="ec2_ModifyVolumeAttribute_cli_topic"></a>

The following code example shows how to use modify-volume-attribute.

AWS CLI
To modify a volume attribute
The following modify-volume-attribute example sets the autoEnableIo attribute of the volume with the ID vol-1234567890abcdef0 to true.

```
aws ec2 modify-volume-attribute \
    --volume-id {{vol-1234567890abcdef0}} \
    --auto-enable-io
```
This command produces no output.
For more information, see [Amazon EBS volume status checks](https://docs.aws.amazon.com/ebs/latest/userguide/monitoring-volume-checks.html) in the *Amazon EBS User Guide*.
+  For API details, see [ModifyVolumeAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-volume-attribute.html) in *AWS CLI Command Reference*.

## modify-volume

<a name="ec2_ModifyVolume_cli_topic"></a>

The following code example shows how to use modify-volume.

AWS CLI
Example 1: To modify a volume by changing its size
The following modify-volume example changes the size of the specified volume to 150GB.

```
aws ec2 modify-volume \
    --size {{150}} \
    --volume-id {{vol-1234567890abcdef0}}
```
Output:

```
{
    "VolumeModification": {
        "TargetSize": 150,
        "TargetVolumeType": "io1",
        "ModificationState": "modifying",
        "VolumeId": " vol-1234567890abcdef0",
        "TargetIops": 100,
        "StartTime": "2019-05-17T11:27:19.000Z",
        "Progress": 0,
        "OriginalVolumeType": "io1",
        "OriginalIops": 100,
        "OriginalSize": 100
    }
}
```
For more information, see [Request Amazon EBS volume modifications](https://docs.aws.amazon.com/ebs/latest/userguide/requesting-ebs-volume-modifications.html) in the *Amazon EBS User Guide*.
Example 2: To modify a volume by changing its type, size, and IOPS value
The following modify-volume example changes the volume type to Provisioned IOPS SSD, sets the target IOPS rate to 10000, and sets the volume size to 350GB.

```
aws ec2 modify-volume \
    --volume-type {{io1}} \
    --iops {{10000}} \
    --size {{350}} \
    --volume-id {{vol-1234567890abcdef0}}
```
Output:
