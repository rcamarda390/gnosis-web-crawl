---
title: "Amazon EC2 examples using AWS CLI: describe-volume-status"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon EC2 examples using AWS CLI: describe-volume-status."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-202.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-ec2-code-examples-204.md
---

# Amazon EC2 examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_ec2_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon EC2 examples using AWS CLI: describe-volume-status.

## describe-volume-status

<a name="ec2_DescribeVolumeStatus_cli_topic"></a>

The following code example shows how to use describe-volume-status.

AWS CLI
Example 1: To describe the status of a single volume
The following describe-volume-status example describes the status for the volume vol-1234567890abcdef0.

```
aws ec2 describe-volume-status \
    --volume-ids {{vol-1234567890abcdef0}}
```
Output:

```
{
    "VolumeStatuses": [
        {
            "VolumeStatus": {
                "Status": "ok",
                "Details": [
                    {
                        "Status": "passed",
                        "Name": "io-enabled"
                    },
                    {
                        "Status": "not-applicable",
                        "Name": "io-performance"
                    }
                ]
            },
            "AvailabilityZone": "us-west-2a",
            "VolumeId": "vol-1234567890abcdef0",
            "Actions": [],
            "Events": []
        }
    ]
}
```
For more information, see [Amazon EBS volume status checks](https://docs.aws.amazon.com/ebs/latest/userguide/monitoring-volume-checks.html) in the *Amazon EBS User Guide*.
Example 2: To describe the status of impaired volumes
The following describe-volume-status example describes the status for all volumes that are impaired. In this example output, there are no impaired volumes.

```
aws ec2 describe-volume-status \
    --filters {{Name=volume-status.status,Values=impaired}}
```
Output:

```
{
    "VolumeStatuses": []
}
```
For more information, see [Work with an impaired Amazon EBS volume](https://docs.aws.amazon.com/ebs/latest/userguide/work_volumes_impaired.html) in the *Amazon EBS User Guide*.
+  For API details, see [DescribeVolumeStatus](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-volume-status.html) in *AWS CLI Command Reference*.

## describe-volumes-modifications

<a name="ec2_DescribeVolumesModifications_cli_topic"></a>

The following code example shows how to use describe-volumes-modifications.

AWS CLI
To describe the modification status for a volume
The following describe-volumes-modifications example describes the volume modification status of the specified volume.

```
aws ec2 describe-volumes-modifications \
    --volume-ids {{vol-1234567890abcdef0}}
```
Output:

```
{
    "VolumesModifications": [
        {
            "TargetSize": 150,
            "TargetVolumeType": "io1",
            "ModificationState": "optimizing",
            "VolumeId": " vol-1234567890abcdef0",
            "TargetIops": 100,
            "StartTime": "2019-05-17T11:27:19.000Z",
            "Progress": 70,
            "OriginalVolumeType": "io1",
            "OriginalIops": 100,
            "OriginalSize": 100
        }
    ]
}
```
For more information, see [Monitor the progress of Amazon EBS volume modifications](https://docs.aws.amazon.com/ebs/latest/userguide/monitoring-volume-modifications.html) in the *Amazon EBS User Guide*.
+  For API details, see [DescribeVolumesModifications](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/ec2/describe-volumes-modifications.html) in *AWS CLI Command Reference*.
