---
title: "Filtering output in the AWS CLI: Identifiers (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Filtering output in the AWS CLI: Identifiers (cont. 1)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-filter.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-filter-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-filter-4.md
---

# Filtering output in the AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-filter.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Filtering output in the AWS CLI: Identifiers (cont. 1).

## Identifiers (cont. 1)

```BASH
$ aws ec2 describe-volumes
{
  "{{Volumes}}": [
    {
      "{{AvailabilityZone}}": "us-west-2a",
      "{{Attachments}}": [
        {
          "{{AttachTime}}": "2013-09-17T00:55:03.000Z",
          "{{InstanceId}}": "i-a071c394",
          "{{VolumeId}}": "vol-e11a5288",
          "{{State}}": "attached",
          "{{DeleteOnTermination}}": true,
          "{{Device}}": "/dev/sda1"
        }
      ],
      "{{VolumeType}}": "standard",
      "{{VolumeId}}": "vol-e11a5288",
      "{{State}}": "in-use",
      "{{SnapshotId}}": "snap-f23ec1c8",
      "{{CreateTime}}": "2013-09-17T00:55:03.000Z",
      "{{Size}}": 30
    },
    {
      "{{AvailabilityZone}}": "us-west-2a",
      "{{Attachments}}": [
        {
          "{{AttachTime}}": "2013-09-18T20:26:16.000Z",
          "{{InstanceId}}": "i-4b41a37c",
          "{{VolumeId}}": "vol-2e410a47",
          "{{State}}": "attached",
          "{{DeleteOnTermination}}": true,
          "{{Device}}": "/dev/sda1"
        }
      ],
      "{{VolumeType}}": "standard",
      "{{VolumeId}}": "vol-2e410a47",
      "{{State}}": "in-use",
      "{{SnapshotId}}": "snap-708e8348",
      "{{CreateTime}}": "2013-09-18T20:26:15.000Z",
      "{{Size}}": 8
    },
    {
      "{{AvailabilityZone}}": "us-west-2a",
      "{{Attachments}}": [
        {
          "{{AttachTime}}": "2020-11-20T19:54:06.000Z",
          "{{InstanceId}}": "i-1jd73kv8",
          "{{VolumeId}}": "vol-a1b3c7nd",
          "{{State}}": "attached",
          "{{DeleteOnTermination}}": true,
          "{{Device}}": "/dev/sda1"
        }
      ],
      "{{VolumeType}}": "standard",
      "{{VolumeId}}": "vol-a1b3c7nd",
      "{{State}}": "in-use",
      "{{SnapshotId}}": "snap-234087fb",
      "{{CreateTime}}": "2020-11-20T19:54:05.000Z",
      "{{Size}}": 15
    }
  ]
}
```

For more information, see [Identifiers](https://jmespath.org/specification.html#identifiers ) on the *JMESPath website*.

## Selecting from a list

<a name="cli-usage-filter-client-side-select-list"></a>

A list or array is an identifier that is followed by a square bracket "" such as Volumes and Attachments in the [Before you start.

Syntax

```
<listName>[ ]
```

To filter through all output from an array, you can use the wildcard notation. [Wildcard](http://jmespath.org/specification.html#wildcard-expressions) expressions are expressions used to return elements using the * notation.

The following example queries all Volumes content.

```BASH
$ aws ec2 describe-volumes \
    --query 'Volumes[*]'
[
  {
    "AvailabilityZone": "us-west-2a",
    "Attachments": [
      {
        "AttachTime": "2013-09-17T00:55:03.000Z",
        "InstanceId": "i-a071c394",
        "VolumeId": "vol-e11a5288",
        "State": "attached",
        "DeleteOnTermination": true,
        "Device": "/dev/sda1"
      }
    ],
    "VolumeType": "standard",
    "VolumeId": "vol-e11a5288",
    "State": "in-use",
    "SnapshotId": "snap-f23ec1c8",
    "CreateTime": "2013-09-17T00:55:03.000Z",
    "Size": 30
  },
  {
    "AvailabilityZone": "us-west-2a",
    "Attachments": [
      {
        "AttachTime": "2020-11-20T19:54:06.000Z",
        "InstanceId": "i-1jd73kv8",
        "VolumeId": "vol-a1b3c7nd",
        "State": "attached",
        "DeleteOnTermination": true,
        "Device": "/dev/sda1"
      }
    ],
    "VolumeType": "standard",
    "VolumeId": "vol-a1b3c7nd",
    "State": "in-use",
    "SnapshotId": "snap-234087fb",
    "CreateTime": "2020-11-20T19:54:05.000Z",
    "Size": 15
  }
]
```

To view a specific volume in the array by index, you call the array index. For example, the first item in the Volumes array has an index of 0, resulting in the Volumes[0] query. For more information about array indexes, see [index expressions](http://jmespath.org/specification.html#index-expressions) on the *JMESPath website*.
