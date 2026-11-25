---
title: "GuardDuty examples using AWS CLI: get-master-account"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use GuardDuty examples using AWS CLI: get-master-account."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-6.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-guardduty-code-examples-8.md
---

# GuardDuty examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_guardduty_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use GuardDuty examples using AWS CLI: get-master-account.

## get-master-account

<a name="guardduty_GetMasterAccount_cli_topic"></a>

The following code example shows how to use get-master-account.

AWS CLI
To retrieve details about your master account in the current region
The following get-master-account example displays the status and details of the master account associated with your detector in the current region.

```
aws guardduty get-master-account \
    --detector-id {{12abc34d567e8fa901bc2d34eexample}}
```
Output:

```
{
    "Master": {
        "InvitationId": "04b94d9704854a73f94e061e8example",
        "InvitedAt": "2020-06-09T22:23:04.970Z",
        "RelationshipStatus": "Enabled",
        "AccountId": "123456789012"
    }
}
```
For more information, see [Understanding the relationship between GuardDuty administrator account and member account](https://docs.aws.amazon.com/guardduty/latest/ug/administrator_member_relationships.html) in the *GuardDuty User Guide*.
+  For API details, see [GetMasterAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/get-master-account.html) in *AWS CLI Command Reference*.

## list-detectors

<a name="guardduty_ListDetectors_cli_topic"></a>

The following code example shows how to use list-detectors.

AWS CLI
To list the available detectors in the current region
The following list-detectors example lists the available detectors in your current AWS region.

```
aws guardduty list-detectors
```
Output:

```
{
    "DetectorIds": [
        "12abc34d567e8fa901bc2d34eexample"
    ]
}
```
For more information, see [Concepts and key terms in Amazon GuardDuty](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_concepts.html) in the *Amazon GuardDuty User Guide*.
+  For API details, see [ListDetectors](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/guardduty/list-detectors.html) in *AWS CLI Command Reference*.

## list-findings

<a name="guardduty_ListFindings_cli_topic"></a>

The following code example shows how to use list-findings.

AWS CLI
Example 1: To list all findings for the current region
The following list-findings example displays a list of all findingIds for the current region sorted by severity from highest to lowest.

```
aws guardduty list-findings \
    --detector-id {{12abc34d567e8fa901bc2d34eexample}} \
    --sort-criteria '{{{"AttributeName": "severity","OrderBy":"DESC"}}}'
```
Output:

```
{
    "FindingIds": [
        "04b8ab50fd29c64fc771b232dexample",
        "5ab8ab50fd21373735c826d3aexample",
        "90b93de7aba69107f05bbe60bexample"
    ]
}
```
For more information, see [Understanding and generating Amazon GuardDuty findings](https://docs.aws.amazon.com/guardduty/latest/ug/guardduty_findings.html) in the *Amazon GuardDuty User Guide*.
Example 2: To list findings for the current region matching a specific finding criteria
The following list-findings example displays a list of all findingIds that match a specified finding type.

```
aws guardduty list-findings \
    --detector-id {{12abc34d567e8fa901bc2d34eexample}} \
    --finding-criteria '{{{"Criterion":{"type": {"Eq":["UnauthorizedAccess:EC2/SSHBruteForce"]}}}}}'
```
Output:
