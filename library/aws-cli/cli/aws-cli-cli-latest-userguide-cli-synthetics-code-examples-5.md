---
title: "CloudWatch Synthetics examples using AWS CLI: disassociate-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_synthetics_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use CloudWatch Synthetics examples using AWS CLI: disassociate-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-synthetics-code-examples-6.md
---

# CloudWatch Synthetics examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_synthetics_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use CloudWatch Synthetics examples using AWS CLI: disassociate-resource.

## disassociate-resource

<a name="synthetics_DisassociateResource_cli_topic"></a>

The following code example shows how to use disassociate-resource.

AWS CLI
To remove a canary from a group
The following disassociate-resource example removes a canary from the group named demo_group.

```
aws synthetics disassociate-resource \
    --group-identifier {{demo_group}} \
    --resource-arn {{arn:aws:synthetics:us-west-2:123456789012:canary:demo_canary}}
```
This command produces no output.
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [DisassociateResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/disassociate-resource.html) in *AWS CLI Command Reference*.

## get-canary-runs

<a name="synthetics_GetCanaryRuns_cli_topic"></a>

The following code example shows how to use get-canary-runs.

AWS CLI
To retrieve a list of runs for a specified canary
The following get-canary-runs example retrieves a list of runs for the canary named demo_canary.

```
aws synthetics get-canary-runs \
    --name {{demo_canary}}
```
Output:

```
{
    "CanaryRuns": [
        {
            "Id": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "Name": "demo_canary",
            "Status": {
                "State": "PASSED",
                "StateReason": "",
                "StateReasonCode": ""
            },
            "Timeline": {
                "Started": "2024-10-16T10:38:57.013000+05:30",
                "Completed": "2024-10-16T10:39:25.793000+05:30"
            },
            "ArtifactS3Location": "cw-syn-results-123456789012-us-west-2/canary/us-west-2/demo_canary-abc-example1234/2024/10/15/13/50-39-690"
        }
    ]
}
```
For more information, see [Synthetic monitoring (canaries)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Synthetics_Canaries.html) in the *Amazon CloudWatch User Guide*.
+  For API details, see [GetCanaryRuns](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/synthetics/get-canary-runs.html) in *AWS CLI Command Reference*.

## get-canary

<a name="synthetics_GetCanary_cli_topic"></a>

The following code example shows how to use get-canary.

AWS CLI
To retrieve complete information about one canary
The following get-canary example retrieves complete information about the canary named demo_canary.

```
aws synthetics get-canary \
    --name {{demo_canary}}
```
Output:
