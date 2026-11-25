---
title: "AWS Control Tower examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Control Tower examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-2.md
---

# AWS Control Tower examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Control Tower examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with AWS Control Tower.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## create-landing-zone

<a name="controltower_CreateLandingZone_cli_topic"></a>

The following code example shows how to use create-landing-zone.

AWS CLI
To create a Control Tower landing zone
The following create-landing-zone example creates AWS Control Tower landing zone.

```
aws controltower create-landing-zone \
    --landing-zone-version {{3.3}} \
    --manifest {{"file://LandingZoneManifest.json"}}
```
Contents of LandingZoneManifest.json:

```
{
    "governedRegions": [
        "us-west-2"
    ],
    "organizationStructure": {
        "security": {
            "name": "Security"
        },
        "sandbox": {
            "name": "Sandbox"
        }
    },
    "centralizedLogging": {
        "accountId": "123456789222",
        "configurations": {
            "loggingBucket": {
                "retentionDays": 365
            },
            "accessLoggingBucket": {
                "retentionDays": 3650
            }
        },
        "enabled": true
    },
    "securityRoles": {
        "accountId": "123456789111"
    },
    "accessManagement": {
        "enabled": true
    }
}
```
Output:

```
{
    "arn": "arn:aws:controltower:us-west-2:123456789012:landingzone/13CJG46WZKXXX4X5",
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Getting started with AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/getting-started-with-control-tower.html) in the *AWS Control Tower User Guide*.
+  For API details, see [CreateLandingZone](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/create-landing-zone.html) in *AWS CLI Command Reference*.

## delete-landing-zone

<a name="controltower_DeleteLandingZone_cli_topic"></a>

The following code example shows how to use delete-landing-zone.

AWS CLI
To decommission a landing zone
The following delete-landing-zone example decommissions the AWS Control Tower landing zone.

```
aws controltower delete-landing-zone \
    --landing-zone-identifier {{arn:aws:controltower:us-west-2:123456789012:landingzone/13CJG46WZKXXX4X5}}
```
Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Decommission an AWS Control Tower landing zone](https://docs.aws.amazon.com/controltower/latest/userguide/decommission-landing-zone.html) in the *AWS Control Tower User Guide*.
+  For API details, see [DeleteLandingZone](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/delete-landing-zone.html) in *AWS CLI Command Reference*.

## disable-baseline

<a name="controltower_DisableBaseline_cli_topic"></a>

The following code example shows how to use disable-baseline.

AWS CLI
To disable a Control Tower baseline
The following disable-baseline example disables an AWS Control Tower baseline.

```
aws controltower disable-baseline \
    --enabled-baseline-identifier {{arn:aws:controltower:us-west-2:123456789012:enabledbaseline/XOM12BEL4YD578CQ2}}
```
Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Types of baselines](https://docs.aws.amazon.com/controltower/latest/userguide/types-of-baselines.html) in the *AWS Control Tower User Guide*.
+  For API details, see [DisableBaseline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/disable-baseline.html) in *AWS CLI Command Reference*.
