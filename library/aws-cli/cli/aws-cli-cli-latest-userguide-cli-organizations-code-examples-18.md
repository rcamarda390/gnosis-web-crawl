---
title: "Organizations examples using AWS CLI: list-targets-for-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Organizations examples using AWS CLI: list-targets-for-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-17.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-19.md
---

# Organizations examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations examples using AWS CLI: list-targets-for-policy.

## list-targets-for-policy

<a name="organizations_ListTargetsForPolicy_cli_topic"></a>

The following code example shows how to use list-targets-for-policy.

AWS CLI
To retrieve a list of the roots, OUs, and accounts that a policy is attached to
The following list-targets-for-policy example gets a list of the roots, OUs, and accounts that the specified policy is attached to. The output includes a list of attachment objects with summary information about the roots, OUs, and accounts the policy is attached to.

```
aws organizations list-targets-for-policy \
    --policy-id {{p-FullAWSAccess}}
```
Output:

```
{
    "Targets": [
        {
            "Arn": "arn:aws:organizations::123456789012:root/o-exampleorgid/r-examplerootid111",
            "Name": "Root",
            "TargetId": "r-examplerootid111",
            "Type": "ROOT"
        },
        {
            "Arn": "arn:aws:organizations::123456789012:account/o-exampleorgid/123456789222",
            "Name": "Developer Test Account",
            "TargetId": "123456789222",
            "Type": "ACCOUNT"
        },
        {
            "Arn": "arn:aws:organizations::123456789012:ou/o-exampleorgid/ou-examplerootid111-exampleouid111",
            "Name": "Accounting",
            "TargetId": "ou-examplerootid111-exampleouid111",
            "Type": "ORGANIZATIONAL_UNIT"
        }
    ]
}
```
For more information, see [Getting information about your organization's policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_info-operations.html) in the *AWS Organizations User Guide*.
+  For API details, see [ListTargetsForPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/list-targets-for-policy.html) in *AWS CLI Command Reference*.

## move-account

<a name="organizations_MoveAccount_cli_topic"></a>

The following code example shows how to use move-account.

AWS CLI
To move an account between roots or OUs
The following move-account example moves the management account in the organization from the root to an OU.

```
aws organizations move-account \
    --account-id {{123456789222}} \
    --source-parent-id {{r-examplerootid111}} \
    --destination-parent-id {{ou-examplerootid111-exampleouid111}}
```
This command produces no output.
For more information, see [Moving accounts to an organizational unit (OU) or between the root and OUs with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/move_account_to_ou.html) in the *AWS Organizations User Guide*.
+  For API details, see [MoveAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/move-account.html) in *AWS CLI Command Reference*.

## remove-account-from-organization

<a name="organizations_RemoveAccountFromOrganization_cli_topic"></a>

The following code example shows how to use remove-account-from-organization.

AWS CLI
To remove an account from an organization as the master account
The following remove-account-from-organization example removes an account from an organization.

```
aws organizations remove-account-from-organization \
    --account-id {{123456789222}}
```
This command produces no output.
For more information, see [Removing a member account from an organization with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_remove.html) in the *AWS Organizations User Guide*.
+  For API details, see [RemoveAccountFromOrganization](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/remove-account-from-organization.html) in *AWS CLI Command Reference*.
