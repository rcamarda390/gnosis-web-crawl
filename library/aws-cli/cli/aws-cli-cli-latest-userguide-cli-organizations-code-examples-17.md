---
title: "Organizations examples using AWS CLI: list-policies"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Organizations examples using AWS CLI: list-policies."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-16.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-organizations-code-examples-18.md
---

# Organizations examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_organizations_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Organizations examples using AWS CLI: list-policies.

## list-policies

<a name="organizations_ListPolicies_cli_topic"></a>

The following code example shows how to use list-policies.

AWS CLI
To retrieve a list of all policies in an organization of a certain type
The following list-policies example gets a list of SCPs, as specified by the --filter parameter.

```
aws organizations list-policies \
    --filter {{SERVICE_CONTROL_POLICY}}
```
The output includes a list of policies with summary information.
Output:

## list-policies (cont. 1)

```
{
    "Policies": [
        {
            "Type": "SERVICE_CONTROL_POLICY",
            "Name": "AllowAllS3Actions",
            "AwsManaged": false,
            "Id": "p-examplepolicyid111",
            "Arn": "arn:aws:organizations::123456789012:policy/service_control_policy/p-examplepolicyid111",
            "Description": "Enables account admins to delegate permissions for any S3 actions to users and roles in their accounts."
        },
        {
            "Type": "SERVICE_CONTROL_POLICY",
            "Name": "AllowAllEC2Actions",
            "AwsManaged": false,
            "Id": "p-examplepolicyid222",
            "Arn": "arn:aws:organizations::123456789012:policy/service_control_policy/p-examplepolicyid222",
            "Description": "Enables account admins to delegate permissions for any EC2 actions to users and roles in their accounts."
        },
        {
            "AwsManaged": true,
            "Description": "Allows access to every operation",
            "Type": "SERVICE_CONTROL_POLICY",
            "Id": "p-FullAWSAccess",
            "Arn": "arn:aws:organizations::aws:policy/service_control_policy/p-FullAWSAccess",
            "Name": "FullAWSAccess"
        }
    ]
}
```
For more information, see [Getting information about your organization's policies](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_info-operations.html) in the *AWS Organizations User Guide*.
+  For API details, see [ListPolicies](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/list-policies.html) in *AWS CLI Command Reference*.

## list-roots

<a name="organizations_ListRoots_cli_topic"></a>

The following code example shows how to use list-roots.

AWS CLI
To retrieve a list of the roots in an organization
The following list-roots example gets the list of roots for an organization.

```
aws organizations list-roots
```
The output includes a list of root structures with summary information.
Output:

```
{
    "Roots": [
        {
            "Name": "Root",
            "Arn": "arn:aws:organizations::123456789012:root/o-exampleorgid/r-examplerootid111",
            "Id": "r-examplerootid111",
            "PolicyTypes": [
                {
                    "Status": "ENABLED",
                    "Type": "SERVICE_CONTROL_POLICY"
                }
            ]
        }
    ]
}
```
For more information, see [Terminology and concepts for AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html) in the *AWS Organizations User Guide*.
+  For API details, see [ListRoots](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/organizations/list-roots.html) in *AWS CLI Command Reference*.
