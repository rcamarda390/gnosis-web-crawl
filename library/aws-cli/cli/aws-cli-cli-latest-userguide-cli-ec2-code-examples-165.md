---
title: "Amazon EC2 examples using AWS CLI: describe-network-interface-permissions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-network-interface-permissions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-164.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-166.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-network-interface-permissions.

## describe-network-interface-permissions

<a name="ec2_DescribeNetworkInterfacePermissions_cli_topic"></a>

The following code example shows how to use describe-network-interface-permissions.

AWS CLI
To describe your network interface permissions
The following describe-network-interface-permissions example describes all of your network interface permissions.

```
aws ec2 describe-network-interface-permissions
```
Output:

```
{
    "NetworkInterfacePermissions": [
        {
            "PermissionState": {
                "State": "GRANTED"
            },
            "NetworkInterfacePermissionId": "eni-perm-06fd19020ede149ea",
            "NetworkInterfaceId": "eni-b909511a",
            "Permission": "INSTANCE-ATTACH",
            "AwsAccountId": "123456789012"
        }
    ]
}
```
For more information, see [Elastic network interfaces](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeNetworkInterfacePermissions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-network-interface-permissions.html) in *AWS CLI Command Reference*.

## describe-network-interfaces

<a name="ec2_DescribeNetworkInterfaces_cli_topic"></a>

The following code example shows how to use describe-network-interfaces.

AWS CLI
To describe your network interfaces
The following describe-network-interfaces example describes all your network interfaces.

```
aws ec2 describe-network-interfaces
```
Output:
