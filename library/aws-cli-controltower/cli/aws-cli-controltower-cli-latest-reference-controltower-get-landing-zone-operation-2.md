---
title: "get-landing-zone-operation: Global Options (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/get-landing-zone-operation.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use get-landing-zone-operation: Global Options (cont. 1)."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-get-landing-zone-operation.md
---

# get-landing-zone-operation

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/get-landing-zone-operation.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use get-landing-zone-operation: Global Options (cont. 1).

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

To get a Control Tower landing zone operation

The following get-landing-zone-operation example gets details of an AWS Control Tower landing zone operation.

```
aws controltower get-landing-zone-operation \
    --operation-identifier a1b2c3d4-5678-90ab-cdef-EXAMPLE11111

```

Output:

```
{
    "operationDetails": {
        "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "operationType": "RESET",
        "startTime": "2025-04-17T03:19:33+00:00",
        "status": "IN_PROGRESS"
    }
}

```

For more information, see [Getting started with AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/getting-started-with-control-tower.html) in the AWS Control Tower User Guide.

## Output

operationDetails -> (structure)

Details about a landing zone operation.

operationType -> (string)

The landing zone operation type.

Valid values:
- DELETE : The DeleteLandingZone operation.
- CREATE : The CreateLandingZone operation.
- UPDATE : The UpdateLandingZone operation.
- RESET : The ResetLandingZone operation.

Possible values:
- DELETE
- CREATE
- UPDATE
- RESET

operationIdentifier -> (string)

The operationIdentifier of the landing zone operation.

Constraints:
- min: 36
- max: 36
- pattern: [a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}

status -> (string)

Valid values:
- SUCCEEDED : The landing zone operation succeeded.
- IN_PROGRESS : The landing zone operation is in progress.
- FAILED : The landing zone operation failed.

Possible values:
- SUCCEEDED
- FAILED
- IN_PROGRESS

startTime -> (timestamp)

The landing zone operation start time.

endTime -> (timestamp)

The landing zone operation end time.

statusMessage -> (string)

If the operation result is FAILED, this string contains a message explaining why the operation failed.
