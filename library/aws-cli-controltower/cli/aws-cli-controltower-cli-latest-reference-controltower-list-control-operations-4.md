---
title: "list-control-operations: Output"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-control-operations.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-control-operations: Output."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-control-operations.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-control-operations-3.md
---

# list-control-operations

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-control-operations.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-control-operations: Output.

## Output

controlOperations -> (list)

Returns a list of output from control operations.

(structure)

A summary of information about the specified control operation.

operationType -> (string)

The type of operation.

Possible values:
- ENABLE_CONTROL
- DISABLE_CONTROL
- UPDATE_ENABLED_CONTROL
- RESET_ENABLED_CONTROL

startTime -> (timestamp)

The time at which a control operation began.

endTime -> (timestamp)

The time at which the control operation was completed.

status -> (string)

The status of the specified control operation.

Possible values:
- SUCCEEDED
- FAILED
- IN_PROGRESS

statusMessage -> (string)

A speficic message displayed as part of the control status.

operationIdentifier -> (string)

The unique identifier of a control operation.

Constraints:
- min: 36
- max: 36
- pattern: [a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}

controlIdentifier -> (string)

The controlIdentifier of a control.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

targetIdentifier -> (string)

The unique identifier of the target of a control operation.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

enabledControlIdentifier -> (string)

The controlIdentifier of an enabled control.

Constraints:
- min: 20
- max: 2048
- pattern: arn:aws[0-9a-zA-Z_\-:\/]+

nextToken -> (string)

A pagination token.

Constraints:
- pattern: .*\S+.*
