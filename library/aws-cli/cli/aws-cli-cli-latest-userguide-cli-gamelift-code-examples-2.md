---
title: "Amazon GameLift Servers examples using AWS CLI: create-fleet"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon GameLift Servers examples using AWS CLI: create-fleet."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples-3.md
---

# Amazon GameLift Servers examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon GameLift Servers examples using AWS CLI: create-fleet.

## create-fleet

<a name="gamelift_CreateFleet_cli_topic"></a>

The following code example shows how to use create-fleet.

AWS CLI
Example 1: To create a basic Linux fleet
The following create-fleet example creates a minimally configured fleet of on-demand Linux instances to host a custom server build. You can complete the configuration by using update-fleet.

```
aws gamelift create-fleet \
    --name {{MegaFrogRaceServer.NA.v2}} \
    --description '{{Hosts for v2 North America}}' \
    --build-id {{build-1111aaaa-22bb-33cc-44dd-5555eeee66ff}} \
    --certificate-configuration '{{CertificateType=GENERATED}}' \
    --ec2-instance-type {{c4.large}} \
    --fleet-type {{ON_DEMAND}} \
    --runtime-configuration '{{ServerProcesses=[{LaunchPath=/local/game/release-na/MegaFrogRace_Server.exe,ConcurrentExecutions=1}]}}'
```
Output:

## create-fleet (cont. 1)

```
{
    "FleetAttributes": {
        "BuildId": "build-1111aaaa-22bb-33cc-44dd-5555eeee66ff",
        "CertificateConfiguration": {
            "CertificateType": "GENERATED"
        },
        "CreationTime": 1496365885.44,
        "Description": "Hosts for v2 North America",
        "FleetArn": "arn:aws:gamelift:us-west-2:123456789012:fleet/fleet-2222bbbb-33cc-44dd-55ee-6666ffff77aa",
        "FleetId": "fleet-2222bbbb-33cc-44dd-55ee-6666ffff77aa",
        "FleetType": "ON_DEMAND",
        "InstanceType": "c4.large",
        "MetricGroups": ["default"],
        "Name": "MegaFrogRace.NA.v2",
        "NewGameSessionProtectionPolicy": "NoProtection",
        "OperatingSystem": "AMAZON_LINUX",
        "ServerLaunchPath": "/local/game/release-na/MegaFrogRace_Server.exe",
        "Status": "NEW"
    }
}
```
For more information, see [Create an Amazon GameLift Servers managed EC2 fleet](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/fleets-creating.html) in the *Amazon GameLift Servers Developer Guide*.
Example 2: To create a basic Windows fleet
The following create-fleet example creates a minimally configured fleet of spot Windows instances to host a custom server build. You can complete the configuration by using update-fleet.

```
aws gamelift create-fleet \
    --name {{MegaFrogRace.NA.v2}} \
    --description '{{Hosts for v2 North America}}' \
    --build-id {{build-2222aaaa-33bb-44cc-55dd-6666eeee77ff}}  \
    --certificate-configuration '{{CertificateType=GENERATED}}' \
    --ec2-instance-type {{c4.large}} \
    --fleet-type {{SPOT}} \
    --runtime-configuration '{{ServerProcesses=[{LaunchPath=C:\game\Bin64.Release.Dedicated\MegaFrogRace_Server.exe,ConcurrentExecutions=1}]}}'
```
Output:
