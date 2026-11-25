---
title: "AWS Control Tower examples using AWS CLI: disable-control"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Control Tower examples using AWS CLI: disable-control."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-3.md
---

# AWS Control Tower examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Control Tower examples using AWS CLI: disable-control.

## disable-control

<a name="controltower_DisableControl_cli_topic"></a>

The following code example shows how to use disable-control.

AWS CLI
To disable a Control Tower control
The following disable-control example disables an AWS Control Tower enabled control.

```
aws controltower disable-control \
    --control-identifier {{arn:aws:controlcatalog:::control/497wrm2xnk1wxlf4obrxxxxxx}} \
    --target-identifier {{arn:aws:organizations::123456789012:ou/o-s64ryxxxxx/ou-oqxx-i5wnxxxx}}
```
Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [About controls in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html) in the *AWS Control Tower User Guide*.
+  For API details, see [DisableControl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/disable-control.html) in *AWS CLI Command Reference*.

## enable-baseline

<a name="controltower_EnableBaseline_cli_topic"></a>

The following code example shows how to use enable-baseline.

AWS CLI
Example 1: To enable a Control Tower baseline that is disabled
The following enable-baseline example enables an AWS Control Tower baseline if baseline IdentityCenterBaseline is disabled.

```
aws controltower enable-baseline \
    --baseline-identifier {{arn:aws:controltower:us-west-2::baseline/17BSJV3IGJ2QSGA2}} \
    --baseline-version {{4.0}} \
    --target-identifier {{arn:aws:organizations::123456789012:ou/o-s64ryixxxx/ou-oq9f-i5wnxxxx}}
```
Output:

```
{
    "arn": "arn:aws:controltower:us-west-2:123456789012:enabledbaseline/XOM12BEL4YD578CQ2",
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Types of baselines](https://docs.aws.amazon.com/controltower/latest/userguide/types-of-baselines.html) in the *AWS Control Tower User Guide*.
Example 2: To enable a Control Tower baseline that is enabled
The following enable-baseline example enables an AWS Control Tower baseline if baseline IdentityCenterBaseline is enabled.

```
aws controltower enable-baseline \
    --baseline-identifier {{arn:aws:controltower:us-west-2::baseline/17BSJV3IGJ2QSGA2}} \
    --baseline-version {{4.0}} \
    --target-identifier {{arn:aws:organizations::123456789012:ou/o-s64ryixxxx/ou-oqxx-i5wnxxxx}} \
    --parameters '{{[{"key":"IdentityCenterEnabledBaselineArn","value":"arn:aws:controltower:us-west-2:123456789012:enabledbaseline/XAJNZNCBC1I386C7B"}]}}'
```
Output:

## enable-baseline (cont. 1)

```
{
    "arn": "arn:aws:controltower:us-west-2:123456789012:enabledbaseline/XOM12BEL4YD578CQ2",
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [Types of baselines](https://docs.aws.amazon.com/controltower/latest/userguide/types-of-baselines.html) in the *AWS Control Tower User Guide*.
+  For API details, see [EnableBaseline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/enable-baseline.html) in *AWS CLI Command Reference*.

## enable-control

<a name="controltower_EnableControl_cli_topic"></a>

The following code example shows how to use enable-control.

AWS CLI
To enable a Control Tower control
The following enable-control example enables an AWS Control Tower control.

```
aws controltower enable-control \
    --control-identifier {{arn:aws:controlcatalog:::control/497wrm2xnk1wxlf4obrxxxxxx}} \
    --target-identifier {{arn:aws:organizations::123456789012:ou/o-s64ryxxxxx/ou-oqxx-i5wnxxxx}}
```
Output:

```
{
    "arn": "arn:aws:controltower:us-west-2:123456789012:enabledcontrol/18J5KBJ3W3VTIRLV",
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}
```
For more information, see [About controls in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html) in the *AWS Control Tower User Guide*.
+  For API details, see [EnableControl](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/enable-control.html) in *AWS CLI Command Reference*.
