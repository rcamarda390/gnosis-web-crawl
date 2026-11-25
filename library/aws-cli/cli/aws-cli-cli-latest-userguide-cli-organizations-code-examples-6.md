---
title: "Organizations examples using AWS CLI: delete-organization"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Organizations examples using AWS CLI: delete-organization."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-7.md
---

# Organizations examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations examples using AWS CLI: delete-organization.

## delete-organization

<a name="organizations_DeleteOrganization_cli_topic"></a>

The following code example shows how to use delete-organization.

AWS CLI
To delete an organization
The following delete-organization example deletes an organization. To perform this operation, you must be an admin of the master account in the organization. The example assumes that you previously removed all the member accounts, OUs, and policies from the organization.

```
aws organizations delete-organization
```
This command produces no output.
For more information, see [Deleting an organization with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_delete.html) in the *AWS Organizations User Guide*.
+  For API details, see [DeleteOrganization](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/delete-organization.html) in *AWS CLI Command Reference*.

## delete-organizational-unit

<a name="organizations_DeleteOrganizationalUnit_cli_topic"></a>

The following code example shows how to use delete-organizational-unit.

AWS CLI
To delete an OU
The following delete-organizational-unit example deletes an OU. The example assumes that you previously removed all accounts and other OUs from the OU.

```
aws organizations delete-organizational-unit \
    --organizational-unit-id {{ou-examplerootid111-exampleouid111}}
```
This command produces no output.
For more information, see [Deleting an organizational unit (OU) with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/delete-ou.html) in the *AWS Organizations User Guide*.
+  For API details, see [DeleteOrganizationalUnit](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/delete-organizational-unit.html) in *AWS CLI Command Reference*.

## delete-policy

<a name="organizations_DeletePolicy_cli_topic"></a>

The following code example shows how to use delete-policy.

AWS CLI
To delete a policy
The following delete-policy example deletes a policy from an organization. The example assumes that you previously detached the policy from all entities.

```
aws organizations delete-policy \
    --policy-id {{p-examplepolicyid111}}
```
This command produces no output.
For more information, see [Deleting organization policies with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_policies_delete.html) in the *AWS Organizations User Guide*.
+  For API details, see [DeletePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/delete-policy.html) in *AWS CLI Command Reference*.

## describe-account

<a name="organizations_DescribeAccount_cli_topic"></a>

The following code example shows how to use describe-account.

AWS CLI
To get the details about an account
The following describe-account example requests details about an account.

```
aws organizations describe-account \
    --account-id {{123456789444}}
```
Output:

```
{
    "Account": {
        "Id": "123456789444",
        "Arn": "arn:aws:organizations::123456789012:account/o-exampleorgid/123456789444",
        "Name": "Beta account",
        "Email": "anika@example.com",
        "JoinedMethod": "INVITED",
        "JoinedTimestamp": 1481756563.134,
        "Paths": [
            "o-exampleorgid/r-examplerootid111/123456789444/"
        ],
        "State": "ACTIVE",
        "Status": "ACTIVE"
    }
}
```
For more information, see [View details of an account in AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_view_account.html) in the *AWS Organizations User Guide*.
+  For API details, see [DescribeAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/describe-account.html) in *AWS CLI Command Reference*.
