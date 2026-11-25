---
title: "IAM examples using AWS CLI: put-user-permissions-boundary"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: put-user-permissions-boundary."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-46.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-48.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: put-user-permissions-boundary.

## put-user-permissions-boundary

<a name="iam_PutUserPermissionsBoundary_cli_topic"></a>

The following code example shows how to use put-user-permissions-boundary.

AWS CLI
Example 1: To apply a permissions boundary based on a custom policy to an IAM user
The following put-user-permissions-boundary example applies a custom policy named intern-boundary as the permissions boundary for the specified IAM user.

```
aws iam put-user-permissions-boundary \
    --permissions-boundary {{arn:aws:iam::123456789012:policy/intern-boundary}} \
    --user-name {{intern}}
```
This command produces no output.
Example 2: To apply a permissions boundary based on an AWS managed policy to an IAM user
The following put-user-permissions-boundary example applies the AWS managed pollicy named PowerUserAccess as the permissions boundary for the specified IAM user.

```
aws iam put-user-permissions-boundary \
    --permissions-boundary {{arn:aws:iam::aws:policy/PowerUserAccess}} \
    --user-name {{developer}}
```
This command produces no output.
For more information, see [Adding and removing IAM identity permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html) in the *AWS IAM User Guide*.
+  For API details, see [PutUserPermissionsBoundary](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/put-user-permissions-boundary.html) in *AWS CLI Command Reference*.

## put-user-policy

<a name="iam_PutUserPolicy_cli_topic"></a>

The following code example shows how to use put-user-policy.

AWS CLI
To attach a policy to an IAM user
The following put-user-policy example attaches a policy to the IAM user named Bob.

```
aws iam put-user-policy \
    --user-name {{Bob}} \
    --policy-name {{ExamplePolicy}} \
    --policy-document {{file://AdminPolicy.json}}
```
Contents of AdminPolicy.json:

```
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "*",
            "Resource": "*"
        }
    ]
}
```
This command produces no output.
The policy is defined as a JSON document in the *AdminPolicy.json* file. (The file name and extension do not have significance.)
For more information, see [Adding and removing IAM identity permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies_manage-attach-detach.html) in the *AWS IAM User Guide*.
+  For API details, see [PutUserPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/put-user-policy.html) in *AWS CLI Command Reference*.

## remove-client-id-from-open-id-connect-provider

<a name="iam_RemoveClientIdFromOpenIdConnectProvider_cli_topic"></a>

The following code example shows how to use remove-client-id-from-open-id-connect-provider.

AWS CLI
To remove the specified client ID from the list of client IDs registered for the specified IAM OpenID Connect provider
The following remove-client-id-from-open-id-connect-provider example removes the client ID My-TestApp-3 from the list of client IDs associated with the IAM OIDC provider whose ARN is arn:aws:iam::123456789012:oidc-provider/example.oidcprovider.com.

```
aws iam remove-client-id-from-open-id-connect-provider \
    --client-id {{My-TestApp-3}} \
    --open-id-connect-provider-arn {{arn:aws:iam::123456789012:oidc-provider/example.oidcprovider.com}}
```
This command produces no output.
For more information, see [Creating OpenID Connect (OIDC) identity providers](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_create_oidc.html) in the *AWS IAM User Guide*.
+  For API details, see [RemoveClientIdFromOpenIdConnectProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/remove-client-id-from-open-id-connect-provider.html) in *AWS CLI Command Reference*.
