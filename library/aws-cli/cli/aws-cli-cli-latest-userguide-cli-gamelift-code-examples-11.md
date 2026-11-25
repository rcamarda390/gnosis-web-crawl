---
title: "Amazon GameLift Servers examples using AWS CLI: describe-game-session-queues"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon GameLift Servers examples using AWS CLI: describe-game-session-queues."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples-12.md
---

# Amazon GameLift Servers examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon GameLift Servers examples using AWS CLI: describe-game-session-queues.

## describe-game-session-queues

<a name="gamelift_DescribeGameSessionQueues_cli_topic"></a>

The following code example shows how to use describe-game-session-queues.

AWS CLI
To view game session queues
The following describe-game-session-queues example retrieves properties for two specified queues.

```
aws gamelift describe-game-session-queues \
    --names {{MegaFrogRace-NA}} {{MegaFrogRace-EU}}
```
Output:

## describe-game-session-queues (cont. 1)

```
{
    "GameSessionQueues": [{
            "Destinations": [{
                    "DestinationArn": "arn:aws:gamelift:us-west-2::fleet/fleet-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
                },
                {
                    "DestinationArn": "arn:aws:gamelift:us-west-2::fleet/fleet-a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
                }
            ],
            "Name": "MegaFrogRace-NA",
            "TimeoutInSeconds": 600,
            "GameSessionQueueArn": "arn:aws:gamelift:us-west-2::gamesessionqueue/MegaFrogRace-NA",
            "PlayerLatencyPolicies": [{
                    "MaximumIndividualPlayerLatencyMilliseconds": 200
                },
                {
                    "MaximumIndividualPlayerLatencyMilliseconds": 100,
                    "PolicyDurationSeconds": 60
                }
            ],
            "FilterConfiguration": {
                "AllowedLocations": ["us-west-2", "ap-south-1", "us-east-1"]
            },
            "PriorityConfiguration": {
                "PriorityOrder": ["LOCATION", "FLEET_TYPE", "DESTINATION"],
                "LocationOrder": ["us-west-2", "ap-south-1", "us-east-1"]
            }
        },
        {
            "Destinations": [{
                "DestinationArn": "arn:aws:gamelift:eu-west-3::fleet/fleet-a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
            }],
            "Name": "MegaFrogRace-EU",
            "TimeoutInSeconds": 600,
            "GameSessionQueueArn": "arn:aws:gamelift:us-west-2::gamesessionqueue/MegaFrogRace-EU"
        }
    ]
}
```
For more information, see [Using Multi-Region Queues](https://docs.aws.amazon.com/gamelift/latest/developerguide/queues-intro.html) in the *Amazon GameLift Developer Guide*.
+  For API details, see [DescribeGameSessionQueues](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/gamelift/describe-game-session-queues.html) in *AWS CLI Command Reference*.

## describe-runtime-configuration

<a name="gamelift_DescribeRuntimeConfiguration_cli_topic"></a>

The following code example shows how to use describe-runtime-configuration.

AWS CLI
To request the runtime configuration for a fleet
The following describe-runtime-configuration example retrieves details about the current runtime configuration for a specified fleet.

```
aws gamelift describe-runtime-configuration \
    --fleet-id {{fleet-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "RuntimeConfiguration": {
        "ServerProcesses": [
            {
                "LaunchPath": "C:\\game\\Bin64.Release.Dedicated\\MegaFrogRace_Server.exe",
                "Parameters": "+gamelift_start_server",
                "ConcurrentExecutions": 3
            },
            {
                "LaunchPath": "C:\\game\\Bin64.Release.Dedicated\\MegaFrogRace_Server.exe",
                "Parameters": "+gamelift_start_server +debug",
                "ConcurrentExecutions": 1
            }
        ],
        "MaxConcurrentGameSessionActivations": 2147483647,
        "GameSessionActivationTimeoutSeconds": 300
    }
}
```
For more information, see [Run Multiple Processes on a Fleet](https://docs.aws.amazon.com/gamelift/latest/developerguide/fleets-multiprocess.html) in the *Amazon GameLift Developer Guide*.
+  For API details, see [DescribeRuntimeConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/gamelift/describe-runtime-configuration.html) in *AWS CLI Command Reference*.
