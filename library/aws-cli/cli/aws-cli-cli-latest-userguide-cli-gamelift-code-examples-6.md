---
title: "Amazon GameLift Servers examples using AWS CLI: delete-game-session-queue"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon GameLift Servers examples using AWS CLI: delete-game-session-queue."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples-7.md
---

# Amazon GameLift Servers examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon GameLift Servers examples using AWS CLI: delete-game-session-queue.

## delete-game-session-queue

<a name="gamelift_DeleteGameSessionQueue_cli_topic"></a>

The following code example shows how to use delete-game-session-queue.

AWS CLI
To delete a game session queue
The following delete-game-session-queue example deletes a specified game session queue.

```
aws gamelift delete-game-session-queue \
    --name {{MegaFrogRace-NA}}
```
This command produces no output.
For more information, see [Configure game session placement](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/queues-intro.html) in the *Amazon GameLift Servers Developer Guide*.
+  For API details, see [DeleteGameSessionQueue](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/gamelift/delete-game-session-queue.html) in *AWS CLI Command Reference*.

## describe-build

<a name="gamelift_DescribeBuild_cli_topic"></a>

The following code example shows how to use describe-build.

AWS CLI
To get information on a custom game build
The following describe-build example retrieves properties for a game server build resource.

```
aws gamelift describe-build \
    --build-id {{build-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "Build": {
        "BuildArn": "arn:aws:gamelift:us-west-2::build/build-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "BuildId": "build-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreationTime": 1496708916.18,
        "Name": "My_Game_Server_Build_One",
        "OperatingSystem": "AMAZON_LINUX",
        "SizeOnDisk": 1304924,
        "Status": "READY",
        "Version": "12345.678"
    }
}
```
For more information, see [Upload a Custom Server Build to GameLift](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/gamelift-build-cli-uploading-builds.html) in the *Amazon GameLift Developer Guide*.
+  For API details, see [DescribeBuild](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/gamelift/describe-build.html) in *AWS CLI Command Reference*.

## describe-ec2-instance-limits

<a name="gamelift_DescribeEc2InstanceLimits_cli_topic"></a>

The following code example shows how to use describe-ec2-instance-limits.

AWS CLI
To retrieve service limits for an EC2 instance type
The following describe-ec2-instance-limits example displays the maximum allowed instances and current instances in use for the specified EC2 instance type in the current Region. The result indicates that only five of the allowed twenty instances are being used.

```
aws gamelift describe-ec2-instance-limits \
    --ec2-instance-type {{m5.large}}
```
Output:

```
{
    "EC2InstanceLimits": [
        {
            "EC2InstanceType": "m5.large",
            "CurrentInstances": 5,
            "InstanceLimit": 20
        }
    ]
}
```
For more information, see [Choose compute resources for a managed fleet](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/gamelift-compute.html) in the *Amazon GameLift Developer Guide*.
+  For API details, see [DescribeEc2InstanceLimits](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/gamelift/describe-ec2-instance-limits.html) in *AWS CLI Command Reference*.

## describe-fleet-attributes

<a name="gamelift_DescribeFleetAttributes_cli_topic"></a>

The following code example shows how to use describe-fleet-attributes.

AWS CLI
Example 1: To view attributes for a list of fleets
The following describe-fleet-attributes example retrieves fleet attributes for two specified fleets. As shown, the requested fleets are deployed with the same build, one for On-Demand instances and one for Spot instances, with some minor configuration differences.

```
aws gamelift describe-fleet-attributes \
    --fleet-ids {{arn:aws:gamelift:us-west-2::fleet/fleet-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} {{fleet-a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
Output:
