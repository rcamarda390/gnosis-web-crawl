---
title: "AWS Control Tower examples using AWS CLI: get-landing-zone"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use AWS Control Tower examples using AWS CLI: get-landing-zone."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-controltower-code-examples-6.md
---

# AWS Control Tower examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_controltower_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use AWS Control Tower examples using AWS CLI: get-landing-zone.

## get-landing-zone

<a name="controltower_GetLandingZone_cli_topic"></a>

The following code example shows how to use get-landing-zone.

AWS CLI
To describe a Control Tower landing zone
The following get-landing-zone example gets details of an AWS Control Tower landing zone.

```
aws controltower get-landing-zone \
    --landing-zone-identifier {{arn:aws:controltower:us-west-2:123456789012:landingzone/13CJG46WZKXXX4X5}}
```
Output:

## get-landing-zone (cont. 1)

```
{
    "landingZone": {
        "arn": "arn:aws:controltower:us-west-2:123456789012:landingzone/13CJG46WZKXXX4X5",
        "driftStatus": {
            "status": "IN_SYNC"
        },
        "latestAvailableVersion": "3.3",
        "manifest": {
            "accessManagement": {
                "enabled": true
            },
            "securityRoles": {
                "accountId": "123456789111"
            },
            "governedRegions": [
                "us-west-2"
            ],
            "organizationStructure": {
                "security": {
                    "name": "Security"
                }
            },
            "centralizedLogging": {
                "accountId": "123456789222",
                "configurations": {
                    "loggingBucket": {
                        "retentionDays": 365
                    },
                    "kmsKeyArn": "arn:aws:kms:us-west-2:123456789012:key/example-key-id",
                    "accessLoggingBucket": {
                        "retentionDays": 3650
                    }
                },
                "enabled": true
            }
        },
        "status": "ACTIVE",
        "version": "3.3"
    }
}
```
For more information, see [Getting started with AWS Control Tower](https://docs.aws.amazon.com/controltower/latest/userguide/getting-started-with-control-tower.html) in the *AWS Control Tower User Guide*.
+  For API details, see [GetLandingZone](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/controltower/get-landing-zone.html) in *AWS CLI Command Reference*.

## list-baselines

<a name="controltower_ListBaselines_cli_topic"></a>

The following code example shows how to use list-baselines.

AWS CLI
To list Control Tower baselines
The following list-baselines example lists all available AWS Control Tower baselines.

```
aws controltower list-baselines
```
Output:
