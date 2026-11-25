---
title: "delete-landing-zone: Global Options (cont. 1)"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/delete-landing-zone.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use delete-landing-zone: Global Options (cont. 1)."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-delete-landing-zone.md
---

# delete-landing-zone

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/delete-landing-zone.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use delete-landing-zone: Global Options (cont. 1).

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

To decommission a landing zone

The following delete-landing-zone example decommissions the AWS Control Tower landing zone.

```
aws controltower delete-landing-zone \
    --landing-zone-identifier arn:aws:controltower:us-west-2:123456789012:landingzone/13CJG46WZKXXX4X5

```

Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}

```

For more information, see [Decommission an AWS Control Tower landing zone](https://docs.aws.amazon.com/controltower/latest/userguide/decommission-landing-zone.html) in the AWS Control Tower User Guide.

## Output

operationIdentifier -> (string)

>A unique identifier assigned to a DeleteLandingZone operation. You can use this identifier as an input parameter of GetLandingZoneOperation to check the operation’s status.

Constraints:
- min: 36
- max: 36
- pattern: [a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}
