---
title: "Amazon EC2 examples using AWS CLI: describe-id-format"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-id-format."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-120.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-122.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-id-format.

## describe-id-format

<a name="ec2_DescribeIdFormat_cli_topic"></a>

The following code example shows how to use describe-id-format.

AWS CLI
Example 1: To describe the ID format of a resource
The following describe-id-format example describes the ID format for security groups.

```
aws ec2 describe-id-format \
    --resource {{security-group}}
```
In the following example output, the Deadline value indicates that the deadline for this resource type to permanently switch from the short ID format to the long ID format expired at 00:00 UTC on August 15, 2018.
Output:

```
{
    "Statuses": [
        {
            "Deadline": "2018-08-15T00:00:00.000Z",
            "Resource": "security-group",
            "UseLongIds": true
        }
    ]
}
```
For more information, see [Manage your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resources.html) in the *Amazon EC2 User Guide*.
Example 2: To describe the ID format for all resources
The following describe-id-format example describes the ID format for all resource types. All resource types that supported the short ID format were switched to use the long ID format.

```
aws ec2 describe-id-format
```
Output:

## describe-id-format (cont. 1)

```
{
    "Statuses": [
        {
            "Deadline": "2016-12-15T00:00:00.000Z",
            "Resource": "instance",
            "UseLongIds": true
        },
        {
            "Deadline": "2018-08-15T00:00:00.000Z",
            "Resource": "network-interface",
            "UseLongIds": true
        },
        {
            "Deadline": "2018-08-15T00:00:00.000Z",
            "Resource": "security-group",
            "UseLongIds": true
        },
        {
            "Deadline": "2016-12-15T00:00:00.000Z",
            "Resource": "snapshot",
            "UseLongIds": true
        },
        {
            "Deadline": "2016-12-15T00:00:00.000Z",
            "Resource": "volume",
            "UseLongIds": true
        }
    ]
}
```
For more information, see [Manage your Amazon EC2 resources](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/resources.html) in the *Amazon EC2 User Guide*.
+  For API details, see [DescribeIdFormat](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-id-format.html) in *AWS CLI Command Reference*.
