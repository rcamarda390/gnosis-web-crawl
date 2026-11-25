---
title: "AWS Control Tower examples using AWS CLI: list-landing-zones"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Control Tower examples using AWS CLI: list-landing-zones."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-10.md
---

# AWS Control Tower examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Control Tower examples using AWS CLI: list-landing-zones.

## list-landing-zones

<a name="controltower_ListLandingZones_cli_topic"></a>

The following code example shows how to use list-landing-zones.

AWS CLI
To list a Control Tower landing zone identifier
The following list-landing-zones example lists a Control Tower landing zone identifier.

```
aws controltower list-landing-zones
```
Output:

```
{
    "landingZones": [
        {
            "arn": "arn:aws:controltower:us-west-2:123456789012:landingzone/13CJG46WZKXXX4X5"
        }
    ]
}
```
For more information, see [Getting started with AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/getting-started-with-control-tower.html) in the *AWS Control Tower User Guide*.
+  For API details, see [ListLandingZones](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/list-landing-zones.html) in *AWS CLI Command Reference*.

## list-tags-for-resource

<a name="controltower_ListTagsForResource_cli_topic"></a>

The following code example shows how to use list-tags-for-resource.

AWS CLI
To list tags for Control Tower enabled controls
The following list-tags-for-resource example lists the tags for AWS Control Tower Enabled Controls.

```
aws controltower list-tags-for-resource \
    --resource-arn {{"arn:aws:controltower:us-west-2:123456789012:enabledcontrol/2H2AWUG4SKG81855"}}
```
Output:

```
{
    "tags": {
        "TestTagKey": "TestTagValue"
    }
}
```
For more information, see [About controls in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html) in the *AWS Control Tower User Guide*.
+  For API details, see [ListTagsForResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/list-tags-for-resource.html) in *AWS CLI Command Reference*.

## reset-enabled-baseline

<a name="controltower_ResetEnabledBaseline_cli_topic"></a>

The following code example shows how to use reset-enabled-baseline.

AWS CLI
To reset a Control Tower enabled baseline
The following reset-enabled-baseline example resets an AWS Control Tower enabled baseline.

```
aws controltower reset-enabled-baseline \
    --enabled-baseline-identifier {{arn:aws:controltower:us-west-2:123456789012:enabledbaseline/XOM12BEL4YD578CQ2}}
```
Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Types of baselines](https://docs.aws.amazon.com/controltower/latest/userguide/types-of-baselines.html) in the *AWS Control Tower User Guide*.
+  For API details, see [ResetEnabledBaseline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/reset-enabled-baseline.html) in *AWS CLI Command Reference*.

## reset-enabled-control

<a name="controltower_ResetEnabledControl_cli_topic"></a>

The following code example shows how to use reset-enabled-control.

AWS CLI
To reset a Control Tower enabled control
The following reset-enabled-control example resets an AWS Control Tower enabled control.

```
aws controltower reset-enabled-control \
    --enabled-control-identifier {{arn:aws:controltower:us-west-2:123456789012:enabledcontrol/2H2AWUG4SKG81855}}
```
Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [About controls in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html) in the *AWS Control Tower User Guide*.
+  For API details, see [ResetEnabledControl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/reset-enabled-control.html) in *AWS CLI Command Reference*.
