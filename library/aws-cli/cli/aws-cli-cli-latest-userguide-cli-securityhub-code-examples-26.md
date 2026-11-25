---
title: "Security Hub CSPM examples using AWS CLI: get-master-account"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Security Hub CSPM examples using AWS CLI: get-master-account."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-25.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-securityhub-code-examples-27.md
---

# Security Hub CSPM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_securityhub_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Security Hub CSPM examples using AWS CLI: get-master-account.

## get-master-account

<a name="securityhub_GetMasterAccount_cli_topic"></a>

The following code example shows how to use get-master-account.

AWS CLI
To retrieve information about an administrator account
The following get-master-account example retrieves information about the administrator account for the requesting account.

```
aws securityhub get-master-account
```
Output:

```
{
    "Master": {
        "AccountId": "123456789012",
        "InvitationId": "7ab938c5d52d7904ad09f9e7c20cc4eb",
        "InvitedAt": "2020-06-01T20:21:18.042000+00:00",
        "MemberStatus": "ASSOCIATED"
    }
}
```
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [GetMasterAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/get-master-account.html) in *AWS CLI Command Reference*.

## get-members

<a name="securityhub_GetMembers_cli_topic"></a>

The following code example shows how to use get-members.

AWS CLI
To retrieve information about selected member accounts
The following get-members example retrieves information about the specified member accounts.

```
aws securityhub get-members \
    --account-ids {{"123456789111"}} {{"123456789222"}}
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
    ],
    "UnprocessedAccounts": [ ]
}
```
For more information, see [Managing administrator and member accounts](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts.html) in the *AWS Security Hub User Guide*.
+  For API details, see [GetMembers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/securityhub/get-members.html) in *AWS CLI Command Reference*.

## get-security-control-definition

<a name="securityhub_GetSecurityControlDefinition_cli_topic"></a>

The following code example shows how to use get-security-control-definition.

AWS CLI
To get security control definition details
The following get-security-control-definition example retrieves definition details for a Security Hub security control. Details include the control title, description, Region availability, parameters, and other information.

```
aws securityhub get-security-control-definition \
    --security-control-id {{ACM.1}}
```
Output:
