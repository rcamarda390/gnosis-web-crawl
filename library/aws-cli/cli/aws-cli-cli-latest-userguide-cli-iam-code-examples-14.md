---
title: "IAM examples using AWS CLI: delete-open-id-connect-provider"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: delete-open-id-connect-provider."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-13.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-15.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: delete-open-id-connect-provider.

## delete-open-id-connect-provider

<a name="iam_DeleteOpenIdConnectProvider_cli_topic"></a>

The following code example shows how to use delete-open-id-connect-provider.

AWS CLI
To delete an IAM OpenID Connect identity provider
The following delete-open-id-connect-provider example deletes the IAM OIDC provider that connects to the provider example.oidcprovider.com.

```
aws iam delete-open-id-connect-provider \
    --open-id-connect-provider-arn {{arn:aws:iam::123456789012:oidc-provider/example.oidcprovider.com}}
```
This command produces no output.
For more information, see [Creating OpenID Connect (OIDC) identity providers](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_oidc.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteOpenIdConnectProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-open-id-connect-provider.html) in *AWS CLI Command Reference*.

## delete-policy-version

<a name="iam_DeletePolicyVersion_cli_topic"></a>

The following code example shows how to use delete-policy-version.

AWS CLI
To delete a version of a managed policy
The following delete-policy-version example deletes the version identified as v2 from the policy whose ARN is arn:aws:iam::123456789012:policy/MyPolicy.

```
aws iam delete-policy-version \
    --policy-arn {{arn:aws:iam::123456789012:policy/MyPolicy}} \
    --version-id {{v2}}
```
This command produces no output.
For more information, see [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the *AWS IAM User Guide*.
+  For API details, see [DeletePolicyVersion](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-policy-version.html) in *AWS CLI Command Reference*.

## delete-policy

<a name="iam_DeletePolicy_cli_topic"></a>

The following code example shows how to use delete-policy.

AWS CLI
To delete an IAM policy
The following delete-policy example deletes the policy whose ARN is arn:aws:iam::123456789012:policy/MySamplePolicy.

```
aws iam delete-policy \
    --policy-arn {{arn:aws:iam::123456789012:policy/MySamplePolicy}}
```
This command produces no output.
For more information, see [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the *AWS IAM User Guide*.
+  For API details, see [DeletePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-policy.html) in *AWS CLI Command Reference*.

## delete-role-permissions-boundary

<a name="iam_DeleteRolePermissionsBoundary_cli_topic"></a>

The following code example shows how to use delete-role-permissions-boundary.

AWS CLI
To delete a permissions boundary from an IAM role
The following delete-role-permissions-boundary example deletes the permissions boundary for the specified IAM role. To apply a permissions boundary to a role, use the put-role-permissions-boundary command.

```
aws iam delete-role-permissions-boundary \
    --role-name {{lambda-application-role}}
```
This command produces no output.
For more information, see [Policies and permissions in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteRolePermissionsBoundary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-role-permissions-boundary.html) in *AWS CLI Command Reference*.

## delete-role-policy

<a name="iam_DeleteRolePolicy_cli_topic"></a>

The following code example shows how to use delete-role-policy.

AWS CLI
To remove a policy from an IAM role
The following delete-role-policy example removes the policy named ExamplePolicy from the role named Test-Role.

```
aws iam delete-role-policy \
    --role-name {{Test-Role}} \
    --policy-name {{ExamplePolicy}}
```
This command produces no output.
For more information, see [IAM role management](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteRolePolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-role-policy.html) in *AWS CLI Command Reference*.
