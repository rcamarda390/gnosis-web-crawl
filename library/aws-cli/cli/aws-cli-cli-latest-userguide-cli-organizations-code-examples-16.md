---
title: "Organizations examples using AWS CLI: list-organizational-units-for-parent"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Organizations examples using AWS CLI: list-organizational-units-for-parent."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-17.md
---

# Organizations examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations examples using AWS CLI: list-organizational-units-for-parent.

## list-organizational-units-for-parent

<a name="organizations_ListOrganizationalUnitsForParent_cli_topic"></a>

The following code example shows how to use list-organizational-units-for-parent.

AWS CLI
To retrieve a list of the OUs in a parent OU or root
The following list-organizational-units-for-parent example gets a list of OUs in a specified root.

```
aws organizations list-organizational-units-for-parent \
    --parent-id {{r-examplerootid111}}
```
The output shows that the specified root contains two OUs and shows details of each.
Output:

```
{
    "OrganizationalUnits": [
        {
            "Name": "AccountingDepartment",
            "Arn": "arn:aws:organizations::o-exampleorgid:ou/r-examplerootid111/ou-examplerootid111-exampleouid111"
        },
        {
            "Name": "ProductionDepartment",
            "Arn": "arn:aws:organizations::o-exampleorgid:ou/r-examplerootid111/ou-examplerootid111-exampleouid222"
        }
    ]
}
```
For more information, see [Managing organizational units (OUs) with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_ous.html) in the *AWS Organizations User Guide*.
+  For API details, see [ListOrganizationalUnitsForParent](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/list-organizational-units-for-parent.html) in *AWS CLI Command Reference*.

## list-parents

<a name="organizations_ListParents_cli_topic"></a>

The following code example shows how to use list-parents.

AWS CLI
To list the parent OUs or roots for an account or child OU
The following list-parents example lists the root or parent OU that contains the account 444444444444.

```
aws organizations list-parents \
    --child-id {{123456789333}}
```
The output shows that the specified account is in the OU with specified ID.
Output:

```
{
    "Parents": [
        {
            "Id": "ou-examplerootid111-exampleouid111",
            "Type": "ORGANIZATIONAL_UNIT"
        }
    ]
}
```
For more information, see [Managing organizational units (OUs) with AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_ous.html) in the *AWS Organizations User Guide*.
+  For API details, see [ListParents](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/list-parents.html) in *AWS CLI Command Reference*.

## list-policies-for-target

<a name="organizations_ListPoliciesForTarget_cli_topic"></a>

The following code example shows how to use list-policies-for-target.

AWS CLI
To retrieve a list of the SCPs attached directly to an account
The following list-policies-for-target example gets a list of all service control policies (SCPs), as specified by the --filter parameter, that are directly attached to an account.

```
aws organizations list-policies-for-target \
    --filter {{SERVICE_CONTROL_POLICY}} \
    --target-id {{123456789333}}
```
The output includes a list of policy structures with summary information about the policies. The list does not include policies that apply to the account because of inheritance from its location in an OU hierarchy.
Output:

```
{
    "Policies": [
        {
            "Type": "SERVICE_CONTROL_POLICY",
            "Name": "AllowAllEC2Actions",
            "AwsManaged": false,
            "Id": "p-examplepolicyid222",
            "Arn": "arn:aws:organizations::o-exampleorgid:policy/service_control_policy/p-examplepolicyid222",
            "Description": "Enables account admins to delegate permissions for any EC2 actions to users and roles in their accounts."
        }
    ]
}
```
For more information, see [Getting information about your organization's policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_info-operations.html) in the *AWS Organizations User Guide*.
+  For API details, see [ListPoliciesForTarget](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/list-policies-for-target.html) in *AWS CLI Command Reference*.
