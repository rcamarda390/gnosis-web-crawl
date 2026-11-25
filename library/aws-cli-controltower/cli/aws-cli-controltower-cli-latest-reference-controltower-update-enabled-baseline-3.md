---
title: "update-enabled-baseline: Examples"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/update-enabled-baseline.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use update-enabled-baseline: Examples."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-update-enabled-baseline.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-update-enabled-baseline-2.md
---

# update-enabled-baseline

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/update-enabled-baseline.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use update-enabled-baseline: Examples.

## Examples

### Note

To use the following examples, you must have the AWS CLI installed and configured. See the [Getting started guide](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-getting-started.md) in the AWS CLI User Guide for more information.

Unless otherwise stated, all examples have unix-like quotation rules. These examples will need to be adapted to your terminal’s quoting rules. See [Using quotation marks with strings](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) in the AWS CLI User Guide .

Example 1: To update a disabled Control Tower baseline

The following update-enabled-baseline example updates an AWS Control Tower enabled baseline if baseline ‘IdentityCenterBaseline’ is disabled.

```
aws controltower update-enabled-baseline \
    --baseline-version 4.0 \
    --enabled-baseline-identifier arn:aws:controltower:us-west-2:123456789012:enabledbaseline/XOM12BEL4YD578CQ2

```

Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}

```

Example 2: To update an enabled Control Tower baseline

The following update-enabled-baseline example updates an AWS Control Tower enabled baseline if baseline ‘IdentityCenterBaseline’ is enabled.

```
aws controltower update-enabled-baseline \
    --baseline-version 4.0 \
    --enabled-baseline-identifier arn:aws:controltower:us-west-2:123456789012:enabledbaseline/XOM12BEL4YD578CQ2 \
    --parameters '[{"key":"IdentityCenterEnabledBaselineArn","value":"arn:aws:controltower:us-west-2:123456789012:enabledbaseline/XAJNZNCBC1I386C7B"}]'

```

Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
}

```

For more information, see [Types of baselines](https://docs.aws.amazon.com/controltower/latest/userguide/types-of-baselines.html) in the AWS Control Tower User Guide.

## Output

operationIdentifier -> (string)

The ID (in UUID format) of the asynchronous UpdateEnabledBaseline operation. This operationIdentifier is used to track status through calls to the GetBaselineOperation API.

Constraints:
- min: 36
- max: 36
- pattern: [a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}
