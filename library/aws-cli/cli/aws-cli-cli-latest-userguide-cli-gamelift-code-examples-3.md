---
title: "Amazon GameLift Servers examples using AWS CLI: create-fleet (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon GameLift Servers examples using AWS CLI: create-fleet (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-gamelift-code-examples-4.md
---

# Amazon GameLift Servers examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_gamelift_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon GameLift Servers examples using AWS CLI: create-fleet (cont. 2).

## create-fleet (cont. 2)

```
{
    "FleetAttributes": {
        "BuildId": "build-2222aaaa-33bb-44cc-55dd-6666eeee77ff",
        "CertificateConfiguration": {
            "CertificateType": "GENERATED"
        },
        "CreationTime": 1496365885.44,
        "Description": "Hosts for v2 North America",
        "FleetArn": "arn:aws:gamelift:us-west-2:123456789012:fleet/fleet-2222bbbb-33cc-44dd-55ee-6666ffff77aa",
        "FleetId": "fleet-2222bbbb-33cc-44dd-55ee-6666ffff77aa",
        "FleetType": "SPOT",
        "InstanceType": "c4.large",
        "MetricGroups": ["default"],
        "Name": "MegaFrogRace.NA.v2",
        "NewGameSessionProtectionPolicy": "NoProtection",
        "OperatingSystem": "WINDOWS_2012",
        "ServerLaunchPath": "C:\\game\\Bin64.Release.Dedicated\\MegaFrogRace_Server.exe",
        "Status": "NEW"
    }
}
```
For more information, see [Create an Amazon GameLift Servers managed EC2 fleet](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/fleets-creating.html) in the *Amazon GameLift Servers Developer Guide*.
Example 3: To create a fully configured fleet
The following create-fleet example creates a fleet of Spot Windows instances for a custom server build, with most commonly used configuration settings provided.

```
aws gamelift create-fleet \
    --name {{MegaFrogRace.NA.v2}} \
    --description '{{Hosts for v2 North America}}' \
    --build-id {{build-2222aaaa-33bb-44cc-55dd-6666eeee77ff}} \
    --certificate-configuration '{{CertificateType=GENERATED}}' \
    --ec2-instance-type {{c4.large}} \
    --ec2-inbound-permissions '{{FromPort=33435,ToPort=33435,IpRange=10.24.34.0/23,Protocol=UDP}}' \
    --fleet-type {{SPOT}} \
    --new-game-session-protection-policy {{FullProtection}} \
    --runtime-configuration {{file://runtime-config.json}} \
    --metric-groups {{default}} \
    --instance-role-arn '{{arn:aws:iam::123456789012:role/GameLiftS3Access}}'
```
Contents of runtime-config.json:

## create-fleet (cont. 3)

```
{
    "GameSessionActivationTimeoutSeconds": 300,
    "MaxConcurrentGameSessionActivations": 2,
    "ServerProcesses": [
        {"LaunchPath": "C:\\game\\Bin64.Release.Dedicated\\MegaFrogRace_Server.exe", "Parameters": "-debug", "ConcurrentExecutions": 1},
        {"LaunchPath": "C:\\game\\Bin64.Release.Dedicated\\MegaFrogRace_Server.exe", "ConcurrentExecutions": 1}
    ]
}
```
Output:

## create-fleet (cont. 4)

```
{
    "FleetAttributes": {
        "InstanceRoleArn": "arn:aws:iam::123456789012:role/GameLiftS3Access",
        "Status": "NEW",
        "InstanceType": "c4.large",
        "FleetArn": "arn:aws:gamelift:us-west-2:123456789012:fleet/fleet-2222bbbb-33cc-44dd-55ee-6666ffff77aa",
        "FleetId": "fleet-2222bbbb-33cc-44dd-55ee-6666ffff77aa",
        "Description": "Hosts for v2 North America",
        "FleetType": "SPOT",
        "OperatingSystem": "WINDOWS_2012",
        "Name": "MegaFrogRace.NA.v2",
        "CreationTime": 1569309011.11,
        "MetricGroups": [
            "default"
        ],
        "BuildId": "build-2222aaaa-33bb-44cc-55dd-6666eeee77ff",
        "ServerLaunchParameters": "abc",
        "ServerLaunchPath": "C:\\game\\Bin64.Release.Dedicated\\MegaFrogRace_Server.exe",
        "NewGameSessionProtectionPolicy": "FullProtection",
        "CertificateConfiguration": {
            "CertificateType": "GENERATED"
        }
    }
}
```
For more information, see [Create an Amazon GameLift Servers managed EC2 fleet](https://docs.aws.amazon.com/gameliftservers/latest/developerguide/fleets-creating.html) in the *Amazon GameLift Servers Developer Guide*.
Example 4: To create a Realtime Servers fleet
The following create-fleet example creates a fleet of Spot instances with a Realtime configuration script that has been uploaded to Amazon GameLift. All Realtime servers are deployed onto Linux machines. For the purposes of this example, assume that the uploaded Realtime script includes multiple script files, with the Init() function located in the script file called MainScript.js. As shown, this file is identified as the launch script in the runtime configuration.
