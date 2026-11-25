---
title: "get-enabled-control: Output"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/get-enabled-control.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use get-enabled-control: Output."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-get-enabled-control.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-get-enabled-control-2.md
---

# get-enabled-control

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/get-enabled-control.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use get-enabled-control: Output.

## Output

enabledControlDetails -> (structure)

Information about the enabled control.

arn -> (string)

The ARN of the enabled control.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

controlIdentifier -> (string)

The control identifier of the enabled control. For information on how to find the controlIdentifier , see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html) .

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

targetIdentifier -> (string)

The ARN of the organizational unit. For information on how to find the targetIdentifier , see [the overview page](https://docs.aws.amazon.com/controltower/latest/APIReference/Welcome.html) .

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

statusSummary -> (structure)

The deployment summary of the enabled control.

status -> (string)

The deployment status of the enabled resource.

Valid values:
- SUCCEEDED : The EnabledControl or EnabledBaseline configuration was deployed successfully.
- UNDER_CHANGE : The EnabledControl or EnabledBaseline configuration is changing.
- FAILED : The EnabledControl or EnabledBaseline configuration failed to deploy.

Possible values:
- SUCCEEDED
- FAILED
- UNDER_CHANGE

lastOperationIdentifier -> (string)

The last operation identifier for the enabled resource.

Constraints:
- min: 36
- max: 36
- pattern: [a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}

driftStatusSummary -> (structure)

The drift status of the enabled control.

driftStatus -> (string)

The drift status of the enabled control.

## Output (cont. 1)

Valid values:
- DRIFTED : The enabledControl deployed in this configuration doesn’t match the configuration that Amazon Web Services Control Tower expected.
- IN_SYNC : The enabledControl deployed in this configuration matches the configuration that Amazon Web Services Control Tower expected.
- NOT_CHECKING : Amazon Web Services Control Tower does not check drift for this enabled control. Drift is not supported for the control type.
- UNKNOWN : Amazon Web Services Control Tower is not able to check the drift status for the enabled control.

Possible values:
- DRIFTED
- IN_SYNC
- NOT_CHECKING
- UNKNOWN

types -> (structure)

An object that categorizes the different types of drift detected for the enabled control.

inheritance -> (structure)

Indicates drift related to inheritance configuration between parent and child controls.

status -> (string)

The status of inheritance drift for the enabled control, indicating whether inheritance configuration matches expectations.

Possible values:
- DRIFTED
- IN_SYNC
- NOT_CHECKING
- UNKNOWN

resource -> (structure)

Indicates drift related to the underlying Amazon Web Services resources managed by the control.

status -> (string)

The status of resource drift for the enabled control, indicating whether the underlying resources match the expected configuration.

Possible values:
- DRIFTED
- IN_SYNC
- NOT_CHECKING
- UNKNOWN

parentIdentifier -> (string)

The ARN of the parent enabled control from which this control inherits its configuration, if applicable.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

targetRegions -> (list)

Target Amazon Web Services Regions for the enabled control.

(structure)

An Amazon Web Services Region in which Amazon Web Services Control Tower expects to find the control deployed.

## Output (cont. 2)

The expected Regions are based on the Regions that are governed by the landing zone. In certain cases, a control is not actually enabled in the Region as expected, such as during drift, or [mixed governance](https://docs.aws.amazon.com/controltower/latest/userguide/region-how.html#mixed-governance) .

name -> (string)

The Amazon Web Services Region name.

Constraints:
- min: 1
- max: 50

parameters -> (list)

Array of EnabledControlParameter objects.

(structure)

Returns a summary of information about the parameters of an enabled control.

key -> (string) [required]

The key of a key/value pair.

value -> (document) [required]

The value of a key/value pair.
