---
title: "AWS Control Tower examples using AWS CLI: reset-landing-zone"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Control Tower examples using AWS CLI: reset-landing-zone."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-11.md
---

# AWS Control Tower examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Control Tower examples using AWS CLI: reset-landing-zone.

## reset-landing-zone

<a name="controltower_ResetLandingZone_cli_topic"></a>

The following code example shows how to use reset-landing-zone.

AWS CLI
To reset a Control Tower landing zone
The following reset-landing-zone example resets a AWS Control Tower landing zone.

```
aws controltower reset-landing-zone \
    --landing-zone-identifier {{arn:aws:controltower:us-west-2:123456789012:landingzone/13CJG46WZKXXX4X5}}
```
Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Getting started with AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/getting-started-with-control-tower.html) in the *AWS Control Tower User Guide*.
+  For API details, see [ResetLandingZone](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/reset-landing-zone.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="controltower_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To tag a Control Tower enabled control
The following tag-resource example tags an AWS Control Tower enabled control.

```
aws controltower tag-resource \
    --resource-arn {{"arn:aws:controltower:us-west-2:123456789012:enabledcontrol/2H2AWUG4SKG81855"}} \
    --tags {{"TestTagKey=TestTagValue"}}
```
This command produces no output.
For more information, see [About controls in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html) in the *AWS Control Tower User Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/tag-resource.html) in *AWS CLI Command Reference*.

## untag-resource

<a name="controltower_UntagResource_cli_topic"></a>

The following code example shows how to use untag-resource.

AWS CLI
To untag a Control Tower enabled control
The following untag-resource example untags an AWS Control Tower enabled control.

```
aws controltower untag-resource \
    --resource-arn {{"arn:aws:controltower:us-west-2:123456789012:enabledcontrol/2H2AWUG4SKG81855"}} \
    --tag-keys {{"TestTagKey"}}
```
This command produces no output.
For more information, see [About controls in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html) in the *AWS Control Tower User Guide*.
+  For API details, see [UntagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/untag-resource.html) in *AWS CLI Command Reference*.
