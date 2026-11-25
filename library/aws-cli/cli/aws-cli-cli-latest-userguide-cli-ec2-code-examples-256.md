---
title: "Amazon EC2 examples using AWS CLI: lock-snapshot"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: lock-snapshot."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-255.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-257.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: lock-snapshot.

## lock-snapshot

<a name="ec2_LockSnapshot_cli_topic"></a>

The following code example shows how to use lock-snapshot.

AWS CLI
Example 1: To lock a snapshot in governance mode
The following lock-snapshot example locks the specified snapshot in governance mode.

```
aws ec2 lock-snapshot \
    --snapshot-id {{snap-0b5e733b4a8df6e0d}} \
    --lock-mode {{governance}} \
    --lock-duration {{365}}
```
Output:

```
{
    "SnapshotId": "snap-0b5e733b4a8df6e0d",
    "LockState": "governance",
    "LockDuration": 365,
    "LockCreatedOn": "2024-05-05T00:56:06.208000+00:00",
    "LockExpiresOn": "2025-05-05T00:56:06.208000+00:00",
    "LockDurationStartTime": "2024-05-05T00:56:06.208000+00:00"
}
```
For more information, see [Snapshot lock](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshot-lock.html) in the *Amazon EBS User Guide*.
Example 2: To lock a snapshot in compliance mode
The following lock-snapshot example lock the specified snapshot in compliance mode.

```
aws ec2 lock-snapshot \
    --snapshot-id {{snap-0163a8524c5b9901f}} \
    --lock-mode {{compliance}} \
    --cool-off-period {{24}} \
    --lock-duration {{365}}
```
Output:

```
{
    "SnapshotId": "snap-0b5e733b4a8df6e0d",
    "LockState": "compliance-cooloff",
    "LockDuration": 365,
    "CoolOffPeriod": 24,
    "CoolOffPeriodExpiresOn": "2024-05-06T01:02:20.527000+00:00",
    "LockCreatedOn": "2024-05-05T01:02:20.527000+00:00",
    "LockExpiresOn": "2025-05-05T01:02:20.527000+00:00",
    "LockDurationStartTime": "2024-05-05T01:02:20.527000+00:00"
}
```
For more information, see [Snapshot lock](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-snapshot-lock.html) in the *Amazon EBS User Guide*.
+  For API details, see [LockSnapshot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/lock-snapshot.html) in *AWS CLI Command Reference*.

## modify-address-attribute

<a name="ec2_ModifyAddressAttribute_cli_topic"></a>

The following code example shows how to use modify-address-attribute.

AWS CLI
To modify the domain name attribute associated with an elastic IP address
The following modify-address-attribute examples modify the domain name attribute of an elastic IP address.
Linux command.

```
aws ec2 modify-address-attribute \
    --allocation-id {{eipalloc-abcdef01234567890}} \
    --domain-name {{example.com}}
```
Windows command.

```
aws ec2 modify-address-attribute {{^}}
    --allocation-id {{eipalloc-abcdef01234567890}} {{^}}
    --domain-name {{example.com}}
```
Output:

```
{
    "Address": {
        "PublicIp": "192.0.2.0",
        "AllocationId": "eipalloc-abcdef01234567890",
        "PtrRecord": "example.net.",
        "PtrRecordUpdate": {
            "Value": "example.com.",
            "Status": "PENDING"
        }
    }
}
```
To monitor the pending change and to view the modified attributes of an elastic IP address, see [describe-addresses-attribute](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-addresses-attribute.html) in the *AWS CLI Command Reference*.
For more information, see [Create a reverse DNS record for email on Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/Using_Elastic_Addressing_Reverse_DNS.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyAddressAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-address-attribute.html) in *AWS CLI Command Reference*.
