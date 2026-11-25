---
title: "Amazon EC2 examples using AWS CLI: modify-hosts"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: modify-hosts."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-259.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-261.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: modify-hosts.

## modify-hosts

<a name="ec2_ModifyHosts_cli_topic"></a>

The following code example shows how to use modify-hosts.

AWS CLI
Example 1: To enable auto-placement for a Dedicated Host
The following modify-hosts example enables auto-placement for a Dedicated Host so that it accepts any untargeted instance launches that match its instance type configuration.

```
aws ec2 modify-hosts \
    --host-ids {{h-06c2f189b4EXAMPLE}} \
    --auto-placement {{on}}
```
Output:

```
{
    "Successful": [
        "h-06c2f189b4EXAMPLE"
    ],
    "Unsuccessful": []
}
```
For more information, see [Modify the auto-placement setting for a Dedicated Host](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/modify-host-auto-placement.html) in the *Amazon EC2 User Guide*.
Example 2: To enable host recovery for a Dedicated Host
The following modify-hosts example enables host recovery for the specified Dedicated Host.

```
aws ec2 modify-hosts \
    --host-ids {{h-06c2f189b4EXAMPLE}} \
    --host-recovery {{on}}
```
Output:

```
{
    "Successful": [
        "h-06c2f189b4EXAMPLE"
    ],
    "Unsuccessful": []
}
```
For more information, see [Modify the auto-placement setting for a Dedicated Host](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/modify-host-auto-placement.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyHosts](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-hosts.html) in *AWS CLI Command Reference*.

## modify-id-format

<a name="ec2_ModifyIdFormat_cli_topic"></a>

The following code example shows how to use modify-id-format.

AWS CLI
Example 1: To enable the longer ID format for a resource
The following modify-id-format example enables the longer ID format for the instance resource type.

```
aws ec2 modify-id-format \
    --resource {{instance}} \
    --use-long-ids
```
This command produces no output.
For more information, see [Manage your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resources.html) in the *Amazon EC2 User Guide*.
Example 2: To disable the longer ID format for a resource
The following modify-id-format example disables the longer ID format for the instance resource type.

```
aws ec2 modify-id-format \
    --resource {{instance}} \
    --no-use-long-ids
```
This command produces no output.
The following modify-id-format example enables the longer ID format for all supported resource types that are within their opt-in period.

```
aws ec2 modify-id-format \
    --resource {{all-current}} \
    --use-long-ids
```
This command produces no output.
For more information, see [Manage your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resources.html) in the *Amazon EC2 User Guide*.
+  For API details, see [ModifyIdFormat](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/modify-id-format.html) in *AWS CLI Command Reference*.
