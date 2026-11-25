---
title: "list-enabled-controls: Output (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-controls.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-enabled-controls: Output (cont. 1)."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-controls.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-enabled-controls-4.md
---

# list-enabled-controls

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-enabled-controls.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-enabled-controls: Output (cont. 1).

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

nextToken -> (string)

Retrieves the next page of results. If the string is empty, the response is the end of the results.
