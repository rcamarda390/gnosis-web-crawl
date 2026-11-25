---
title: "Organizations examples using AWS CLI: leave-organization"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Organizations examples using AWS CLI: leave-organization."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-10.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-12.md
---

# Organizations examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations examples using AWS CLI: leave-organization.

## leave-organization

<a name="organizations_LeaveOrganization_cli_topic"></a>

The following code example shows how to use leave-organization.

AWS CLI
To leave an organization as a member account
The following leave-organization example requests that a member account leave the organization it is currently a member of.

```
aws organizations leave-organization
```
This command produces no output.
For more information, see [Leaving an organization from a member account with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_leave-as-member.html) in the *AWS Organizations User Guide*.
+  For API details, see [LeaveOrganization](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/leave-organization.html) in *AWS CLI Command Reference*.

## list-accounts-for-parent

<a name="organizations_ListAccountsForParent_cli_topic"></a>

The following code example shows how to use list-accounts-for-parent.

AWS CLI
To retrieve a list of all of the accounts in a specified parent root or OU
The following list-accounts-for-parent example requests a list of the accounts in an OU.

```
aws organizations list-accounts-for-parent \
    --parent-id {{ou-examplerootid111-exampleouid111}}
```
The output includes a list of account summary objects.
Output:

```
{
    "Accounts": [
        {
            "Arn": "arn:aws:organizations::123456789012:account/o-exampleorgid/123456789222",
            "JoinedMethod": "INVITED",
            "JoinedTimestamp": 1481835795.536,
            "Id": "123456789222",
            "Name": "Development Account",
            "Email": "juan@example.com",
            "Paths": [
                "o-exampleorgid/r-examplerootid111/123456789012/"
            ],
            "State": "ACTIVE",
            "Status": "ACTIVE"
        },
        {
            "Arn": "arn:aws:organizations::123456789012:account/o-exampleorgid/123456789333",
            "JoinedMethod": "INVITED",
            "JoinedTimestamp": 1481835812.143,
            "Id": "123456789333",
            "Name": "Test Account",
            "Email": "anika@example.com",
            "Paths": [
                "o-exampleorgid/r-examplerootid111/123456789012/"
            ],
            "State": "ACTIVE",
            "Status": "ACTIVE"
        }
    ]
}
```
For more information, see [Managing accounts in an organization with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts.html) in the *AWS Organizations User Guide*.
+  For API details, see [ListAccountsForParent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/list-accounts-for-parent.html) in *AWS CLI Command Reference*.

## list-accounts

<a name="organizations_ListAccounts_cli_topic"></a>

The following code example shows how to use list-accounts.

AWS CLI
To retrieve a list of all of the accounts in an organization
The following list-accounts example requests a list of the accounts in an organization.

```
aws organizations list-accounts
```
The output includes a list of account summary objects.
Output:
