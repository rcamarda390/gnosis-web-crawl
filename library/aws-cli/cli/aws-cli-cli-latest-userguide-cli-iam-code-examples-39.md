---
title: "IAM examples using AWS CLI: list-organizations-features"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: list-organizations-features."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-38.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-40.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: list-organizations-features.

## list-organizations-features

<a name="iam_ListOrganizationsFeatures_cli_topic"></a>

The following code example shows how to use list-organizations-features.

AWS CLI
To list the centralized root access features enabled for your organization
The following list-organizations-features example lists the centralized root access features enabled for your organization.

```
aws iam list-organizations-features
```
Output:

```
{
    "EnabledFeatures": [
        "RootCredentialsManagement",
        "RootSessions"
    ],
    "OrganizationId": "o-aa111bb222"
}
```
For more information, see [Centrally manage root access for member accounts](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_root-user.html#id_root-user-access-management) in the *AWS IAM User Guide*.
+  For API details, see [ListOrganizationsFeatures](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/list-organizations-features.html) in *AWS CLI Command Reference*.

## list-policies-granting-service-access

<a name="iam_ListPoliciesGrantingServiceAccess_cli_topic"></a>

The following code example shows how to use list-policies-granting-service-access.

AWS CLI
To list the policies that grant a principal access to the specified service
The following list-policies-granting-service-access example retrieves the list of policies that grant the IAM user sofia access to AWS CodeCommit service.

```
aws iam list-policies-granting-service-access \
    --arn {{arn:aws:iam::123456789012:user/sofia}} \
    --service-namespaces {{codecommit}}
```
Output:

```
{
    "PoliciesGrantingServiceAccess": [
        {
            "ServiceNamespace": "codecommit",
            "Policies": [
                {
                    "PolicyName": "Grant-Sofia-Access-To-CodeCommit",
                    "PolicyType": "INLINE",
                    "EntityType": "USER",
                    "EntityName": "sofia"
                }
            ]
        }
    ],
    "IsTruncated": false
}
```
For more information, see [Using IAM with CodeCommit: Git credentials, SSH keys, and AWS access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_ssh-keys.html) in the *AWS IAM User Guide*.
+  For API details, see [ListPoliciesGrantingServiceAccess](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/list-policies-granting-service-access.html) in *AWS CLI Command Reference*.

## list-policies

<a name="iam_ListPolicies_cli_topic"></a>

The following code example shows how to use list-policies.

AWS CLI
To list managed policies that are available to your AWS account
The following list-policies example returns a collection of the first three managed policies available in the current AWS account.

```
aws iam list-policies \
    --max-items {{3}}
```
Output:
