---
title: "get-baseline-operation: Global Options (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/get-baseline-operation.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use get-baseline-operation: Global Options (cont. 1)."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-get-baseline-operation.md
---

# get-baseline-operation

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/get-baseline-operation.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use get-baseline-operation: Global Options (cont. 1).

## Global Options (cont. 1)

The formatting style to be used for binary blobs. The default format is base64. The base64 format expects binary blobs to be provided as a base64 encoded string. The raw-in-base64-out format preserves compatibility with AWS CLI V1 behavior and binary values must be passed literally. When providing contents from a file that map to a binary blob fileb:// will always be treated as binary and use the file contents directly regardless of the cli-binary-format setting. When using file:// the file contents will need to properly formatted for the configured cli-binary-format.
- base64
- raw-in-base64-out

--no-cli-pager (boolean)

Disable cli pager for output.

--cli-auto-prompt (boolean)

Automatically prompt for CLI input parameters.

--no-cli-auto-prompt (boolean)

Disable automatically prompt for CLI input parameters.

--cli-error-format (string)

The formatting style for error output. By default, errors are displayed in enhanced format.
- legacy
- json
- yaml
- text
- table
- enhanced

--help (boolean)

Display help for the command/subcommand.

## Examples

### Note

To use the following examples, you must have the AWS CLI installed and configured. See the [Getting started guide](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-getting-started.md) in the AWS CLI User Guide for more information.

Unless otherwise stated, all examples have unix-like quotation rules. These examples will need to be adapted to your terminal’s quoting rules. See [Using quotation marks with strings](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) in the AWS CLI User Guide .

To get a Control Tower baseline operation

The following get-baseline-operation example gets details of an AWS Control Tower baseline operation.

```
aws controltower get-baseline-operation \
    --operation-identifier "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"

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

For more information, see [Types of baselines](https://docs.aws.amazon.com/controltower/latest/userguide/types-of-baselines.html) in the AWS Control Tower User Guide.

## Output

baselineOperation -> (structure)

A baselineOperation object that shows information about the specified operation ID.

operationIdentifier -> (string)

The identifier of the specified operation.

Constraints:
- min: 36
- max: 36
- pattern: [a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}

operationType -> (string)

An enumerated type (enum ) with possible values of ENABLE_BASELINE , DISABLE_BASELINE , UPDATE_ENABLED_BASELINE , or RESET_ENABLED_BASELINE .

Possible values:
- ENABLE_BASELINE
- DISABLE_BASELINE
- UPDATE_ENABLED_BASELINE
- RESET_ENABLED_BASELINE

status -> (string)

An enumerated type (enum ) with possible values of SUCCEEDED , FAILED , or IN_PROGRESS .

Possible values:
- SUCCEEDED
- FAILED
- IN_PROGRESS

startTime -> (timestamp)

The start time of the operation, in ISO 8601 format.

endTime -> (timestamp)

The end time of the operation (if applicable), in ISO 8601 format.

statusMessage -> (string)

A status message that gives more information about the operation’s status, if applicable.
