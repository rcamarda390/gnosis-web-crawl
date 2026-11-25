---
title: "AWS Control Tower examples using AWS CLI: update-landing-zone"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Control Tower examples using AWS CLI: update-landing-zone."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-11.md
---

# AWS Control Tower examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Control Tower examples using AWS CLI: update-landing-zone.

## update-landing-zone

<a name="controltower_UpdateLandingZone_cli_topic"></a>

The following code example shows how to use update-landing-zone.

AWS CLI
To update a Control Tower landing zone
The following update-landing-zone example updates AWS Control Tower landing zone.

```
aws controltower update-landing-zone \
    --landing-zone-identifier {{arn:aws:controltower:us-west-2:123456789012:landingzone/13CJG46WZKXXX4X5}} \
    --landing-zone-version {{3.3}} \
    --manifest {{"file://UpdateLandingZoneManifest.json"}}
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
For more information, see [Getting started with AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/getting-started-with-control-tower.html) in the *AWS Control Tower User Guide*.
+  For API details, see [UpdateLandingZone](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/update-landing-zone.html) in *AWS CLI Command Reference*.
