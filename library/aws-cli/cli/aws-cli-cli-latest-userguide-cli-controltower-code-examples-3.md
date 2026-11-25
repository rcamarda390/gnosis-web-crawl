---
title: "AWS Control Tower examples using AWS CLI: get-baseline-operation"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Control Tower examples using AWS CLI: get-baseline-operation."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-4.md
---

# AWS Control Tower examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Control Tower examples using AWS CLI: get-baseline-operation.

## get-baseline-operation

<a name="controltower_GetBaselineOperation_cli_topic"></a>

The following code example shows how to use get-baseline-operation.

AWS CLI
To get a Control Tower baseline operation
The following get-baseline-operation example gets details of an AWS Control Tower baseline operation.

```
aws controltower get-baseline-operation \
    --operation-identifier {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "baselineOperation": {
        "endTime": "2025-04-17T23:48:46+00:00",
        "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "operationType": "ENABLE_BASELINE",
        "startTime": "2025-04-17T23:46:37+00:00",
        "status": "SUCCEEDED",
        "statusMessage": "AWS Control Tower completed the baseline operation successfully."
    }
}
```
For more information, see [Types of baselines](https://docs.aws.amazon.com/controltower/latest/userguide/types-of-baselines.html) in the *AWS Control Tower User Guide*.
+  For API details, see [GetBaselineOperation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/get-baseline-operation.html) in *AWS CLI Command Reference*.

## get-baseline

<a name="controltower_GetBaseline_cli_topic"></a>

The following code example shows how to use get-baseline.

AWS CLI
To get a Control Tower baseline
The following get-baseline example gets details of an AWS Control Tower baseline.

```
aws controltower get-baseline \
    --baseline-identifier {{arn:aws:controltower:us-west-2::baseline/LN25R72TTG6IGPTQ}}
```
Output:

```
{
    "arn": "arn:aws:controltower:us-west-2::baseline/LN25R72TTG6IGPTQ",
    "description": "Sets up shared resources for AWS Identity Center, which prepares the AWSControlTowerBaseline to set up Identity Center access for accounts.",
    "name": "IdentityCenterBaseline"
}
```
For more information, see [Types of baselines](https://docs.aws.amazon.com/controltower/latest/userguide/types-of-baselines.html) in the *AWS Control Tower User Guide*.
+  For API details, see [GetBaseline](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/get-baseline.html) in *AWS CLI Command Reference*.

## get-control-operation

<a name="controltower_GetControlOperation_cli_topic"></a>

The following code example shows how to use get-control-operation.

AWS CLI
To get Control Tower control operations
The following get-control-operation example gets details of an AWS Control Tower control operation.

```
aws controltower get-control-operation \
    --operation-identifier {{"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"}}
```
Output:

```
{
    "controlOperation": {
        "controlIdentifier": "arn:aws:controlcatalog:::control/497wrm2xnk1wxlf4obrdo7mej",
        "enabledControlIdentifier": "arn:aws:controltower:us-west-2:123456789012:enabledcontrol/18J5KBJ3W3VTIRLV",
        "endTime": "2025-04-17T03:08:55+00:00",
        "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "operationType": "ENABLE_CONTROL",
        "startTime": "2025-04-17T03:07:52+00:00",
        "status": "SUCCEEDED",
        "statusMessage": "Operation was successful.",
        "targetIdentifier": "arn:aws:organizations::123456789012:ou/o-s64ryixxxx/ou-oqxx-i5wnxxxx"
    }
}
```
For more information, see [About controls in AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/controlreference/controls.html) in the *AWS Control Tower User Guide*.
+  For API details, see [GetControlOperation](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/get-control-operation.html) in *AWS CLI Command Reference*.
