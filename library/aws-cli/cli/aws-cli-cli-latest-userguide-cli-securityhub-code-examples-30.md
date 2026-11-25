---
title: "Security Hub CSPM examples using AWS CLI: list-finding-aggregators"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: list-finding-aggregators."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-29.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-31.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: list-finding-aggregators.

## list-finding-aggregators

<a name="securityhub_ListFindingAggregators_cli_topic"></a>

The following code example shows how to use list-finding-aggregators.

AWS CLI
To list the available widgets
The following list-finding-aggregators example returns the ARN of the finding aggregation configuration.

```
aws securityhub list-finding-aggregators
```
Output:

```
{
    "FindingAggregators": [
        {
            "FindingAggregatorArn": "arn:aws:securityhub:us-west-2:123456789012:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        }
    ]
}
```
For more information, see [Viewing the current finding aggregation configuration](https://docs.aws.amazon.com/securityhub/latest/userguide/finding-aggregation-view-config.html) in the *AWS Security Hub User Guide*.
+  For API details, see [ListFindingAggregators](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/list-finding-aggregators.html) in *AWS CLI Command Reference*.

## list-invitations

<a name="securityhub_ListInvitations_cli_topic"></a>

The following code example shows how to use list-invitations.

AWS CLI
To display a list of invitations
The following list-invitations example retrieves the list of invitations sent to the requesting account.

```
aws securityhub list-invitations
```
Output:

```
{
    "Invitations": [
        {
            "AccountId": "123456789012",
            "InvitationId": "7ab938c5d52d7904ad09f9e7c20cc4eb",
            "InvitedAt": "2020-06-01T20:21:18.042000+00:00",
            "MemberStatus": "ASSOCIATED"
        }
    ]
}
```
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [ListInvitations](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/list-invitations.html) in *AWS CLI Command Reference*.

## list-members

<a name="securityhub_ListMembers_cli_topic"></a>

The following code example shows how to use list-members.

AWS CLI
To retrieve a list of member accounts
The following list-members example returns the list of member accounts for the requesting administrator account.

```
aws securityhub list-members
```
Output:

```
{
    "Members": [
        {
            "AccountId": "123456789111",
            "AdministratorId": "123456789012",
            "InvitedAt": "2020-06-01T20:15:15.289000+00:00",
            "MasterId": "123456789012",
            "MemberStatus": "ASSOCIATED",
            "UpdatedAt": "2020-06-01T20:15:15.289000+00:00"
        },
        {
            "AccountId": "123456789222",
            "AdministratorId": "123456789012",
            "InvitedAt": "2020-06-01T20:15:15.289000+00:00",
            "MasterId": "123456789012",
            "MemberStatus": "ASSOCIATED",
            "UpdatedAt": "2020-06-01T20:15:15.289000+00:00"
        }
    ]
}
```
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [ListMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/list-members.html) in *AWS CLI Command Reference*.
