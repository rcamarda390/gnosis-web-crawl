---
title: "GuardDuty examples using AWS CLI: get-detector"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use GuardDuty examples using AWS CLI: get-detector."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-6.md
---

# GuardDuty examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GuardDuty examples using AWS CLI: get-detector.

## get-detector

<a name="guardduty_GetDetector_cli_topic"></a>

The following code example shows how to use get-detector.

AWS CLI
To retrieve details of a specific detector
The following get-detector example displays the configurations details of the specified detector.

```
aws guardduty get-detector \
    --detector-id {{12abc34d567e8fa901bc2d34eexample}}
```
Output:

```
{
    "Status": "ENABLED",
    "ServiceRole": "arn:aws:iam::123456789012:role/aws-service-role/guardduty.amazonaws.com/AWSServiceRoleForAmazonGuardDuty",
    "Tags": {},
    "FindingPublishingFrequency": "SIX_HOURS",
    "UpdatedAt": "2018-11-07T03:24:22.938Z",
    "CreatedAt": "2017-12-22T22:51:31.940Z"
}
```
For more information, see [Concepts and key terms in Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_concepts.html) in the *Amazon GuardDuty User Guide*.
+  For API details, see [GetDetector](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/get-detector.html) in *AWS CLI Command Reference*.

## get-findings

<a name="guardduty_GetFindings_cli_topic"></a>

The following code example shows how to use get-findings.

AWS CLI
Example 1: To retrieve the details of a specific finding
The following get-findings example retrieves the full JSON finding details of the specified finding.

```
aws guardduty get-findings \
    --detector-id {{12abc34d567e8fa901bc2d34eexample}} \
    --finding-ids {{1ab92989eaf0e742df4a014d5example}}
```
Output:
