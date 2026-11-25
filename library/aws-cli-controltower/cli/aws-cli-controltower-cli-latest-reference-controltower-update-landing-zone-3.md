---
title: "update-landing-zone: Examples"
category: cli
audience: agent
tags: ["aws-cli-controltower"]
source_url: https://docs.aws.amazon.com/cli/latest/reference/controltower/update-landing-zone.html
last_reviewed: 2026-11-25
verified_against: "aws-cli-controltower snapshot Needs verification 2026-11-25"
task: "Use update-landing-zone: Examples."
relates_to:
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-update-landing-zone.md
  - by-subject/aws-cli-controltower/cli/aws-cli-controltower-cli-latest-reference-controltower-update-landing-zone-2.md
---

# update-landing-zone

> Source: https://docs.aws.amazon.com/cli/latest/reference/controltower/update-landing-zone.html · Verified against: aws-cli-controltower snapshot Needs verification 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use update-landing-zone: Examples.

## Examples

### Note

To use the following examples, you must have the AWS CLI installed and configured. See the [Getting started guide](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chap-getting-started.md) in the AWS CLI User Guide for more information.

Unless otherwise stated, all examples have unix-like quotation rules. These examples will need to be adapted to your terminal’s quoting rules. See [Using quotation marks with strings](by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-usage-parameters-quoting-strings.md) in the AWS CLI User Guide .

To update a Control Tower landing zone

The following update-landing-zone example updates AWS Control Tower landing zone.

```
aws controltower update-landing-zone \
    --landing-zone-identifier arn:aws:controltower:us-west-2:123456789012:landingzone/13CJG46WZKXXX4X5 \
    --landing-zone-version 3.3 \
    --manifest "file://UpdateLandingZoneManifest.json"

```

Contents of UpdateLandingZoneManifest.json:

```
{
    "governedRegions": [
        "us-west-2"
    ],
    "organizationStructure": {
        "security": {
            "name": "Security"
        },
        "sandbox": {
            "name": "Sandbox"
        }
    },
    "centralizedLogging": {
        "accountId": "123456789222",
        "configurations": {
            "loggingBucket": {
                "retentionDays": 365
            },
            "accessLoggingBucket": {
                "retentionDays": 3650
            }
        },
        "enabled": true
    },
    "securityRoles": {
        "accountId": "123456789111"
    },
    "accessManagement": {
        "enabled": true
    }
}

```

Output:

```
{
    "operationIdentifier": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
}

```

For more information, see [Getting started with AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/getting-started-with-control-tower.html) in the AWS Control Tower User Guide.

## Output

operationIdentifier -> (string)

A unique identifier assigned to a UpdateLandingZone operation. You can use this identifier as an input of GetLandingZoneOperation to check the operation’s status.

Constraints:
- min: 36
- max: 36
- pattern: [a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}
