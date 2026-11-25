---
title: "list-landing-zone-operations: Examples"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-landing-zone-operations.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use list-landing-zone-operations: Examples."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-landing-zone-operations.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-list-landing-zone-operations-2.md
---

# list-landing-zone-operations

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/list-landing-zone-operations.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use list-landing-zone-operations: Examples.

## Examples

### Note

To use the following examples, you must have the AWS CLI installed and configured. See the [Getting started guide](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-getting-started.md) in the AWS CLI User Guide for more information.

Unless otherwise stated, all examples have unix-like quotation rules. These examples will need to be adapted to your terminal’s quoting rules. See [Using quotation marks with strings](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) in the AWS CLI User Guide .

To list Control Tower landing zone operations

The following list-landing-zone-operations example lists AWS Control Tower landing zone operations.

```
aws controltower list-landing-zone-operations

```

Output:

```
{
    "landingZoneOperations": [
        {
            "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "operationType": "RESET",
            "status": "SUCCEEDED"
        },
        {
            "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
            "operationType": "RESET",
            "status": "SUCCEEDED"
        },
        {
            "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "operationType": "UPDATE",
            "status": "SUCCEEDED"
        },
        {
            "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE44444",
            "operationType": "UPDATE",
            "status": "SUCCEEDED"
        }
    ]
}

```

For more information, see [Getting started with AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/getting-started-with-control-tower.html) in the AWS Control Tower User Guide.

## Output

landingZoneOperations -> (list)

Lists landing zone operations.

(structure)

Returns a summary of information about a landing zone operation.

operationType -> (string)

The type of the landing zone operation.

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

The status of the landing zone operation.

Possible values:
- SUCCEEDED
- FAILED
- IN_PROGRESS

nextToken -> (string)

Retrieves the next page of results. If the string is empty, the response is the end of the results.
