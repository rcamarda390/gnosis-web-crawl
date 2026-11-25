---
title: "Amazon EC2 examples using AWS CLI: restore-address-to-classic"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: restore-address-to-classic."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-302.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-304.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: restore-address-to-classic.

## restore-address-to-classic

<a name="ec2_RestoreAddressToClassic_cli_topic"></a>

The following code example shows how to use restore-address-to-classic.

AWS CLI
To restore an address to EC2-Classic
The following restore-address-to-classic example restores Elastic IP address 198.51.100.0 to the EC2-Classic platform.

```
aws ec2 restore-address-to-classic \
    --public-ip {{198.51.100.0}}
```
Output:

```
{
    "Status": "MoveInProgress",
    "PublicIp": "198.51.100.0"
}
```
For more information, see [Elastic IP addresses](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/elastic-ip-addresses-eip.html) in the *Amazon EC2 User Guide*.
+  For API details, see [RestoreAddressToClassic](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/restore-address-to-classic.html) in *AWS CLI Command Reference*.

## restore-image-from-recycle-bin

<a name="ec2_RestoreImageFromRecycleBin_cli_topic"></a>

The following code example shows how to use restore-image-from-recycle-bin.

AWS CLI
To restore an image from the Recycle Bin
The following restore-image-from-recycle-bin example restores AMI ami-0111222333444abcd from the Recycle Bin.

```
aws ec2 restore-image-from-recycle-bin \
    --image-id {{ami-0111222333444abcd}}
```
Output:

```
{
    "Return": true
}
```
For more information, see [Recover deleted AMIs from the Recycle Bin](https://docs.aws.amazon.com/ebs/latest/userguide/recycle-bin-working-with-amis.html) in the *Amazon EBS User Guide*.
+  For API details, see [RestoreImageFromRecycleBin](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/restore-image-from-recycle-bin.html) in *AWS CLI Command Reference*.

## restore-managed-prefix-list-version

<a name="ec2_RestoreManagedPrefixListVersion_cli_topic"></a>

The following code example shows how to use restore-managed-prefix-list-version.

AWS CLI
To restore a prefix list version
The following restore-managed-prefix-list-version example restores the entries from version 1 of the specified prefix list.

```
aws ec2 restore-managed-prefix-list-version \
    --prefix-list-id {{pl-0123456abcabcabc1}} \
    --current-version {{2}} \
    --previous-version {{1}}
```
Output:

```
{
    "PrefixList": {
        "PrefixListId": "pl-0123456abcabcabc1",
        "AddressFamily": "IPv4",
        "State": "restore-in-progress",
        "PrefixListArn": "arn:aws:ec2:us-west-2:123456789012:prefix-list/pl-0123456abcabcabc1",
        "PrefixListName": "vpc-cidrs",
        "MaxEntries": 10,
        "Version": 2,
        "OwnerId": "123456789012"
    }
}
```
For more information, see [Managed prefix lists](https://docs.aws.amazon.com/vpc/latest/userguide/managed-prefix-lists.html) in the *Amazon VPC User Guide*.
+  For API details, see [RestoreManagedPrefixListVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/restore-managed-prefix-list-version.html) in *AWS CLI Command Reference*.
