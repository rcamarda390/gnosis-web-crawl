---
title: "IAM examples using AWS CLI: untag-policy"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: untag-policy."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-53.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-55.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: untag-policy.

## untag-policy

<a name="iam_UntagPolicy_cli_topic"></a>

The following code example shows how to use untag-policy.

AWS CLI
To remove a tag from a customer managed policy
The following untag-policy example removes any tag with the key name 'Department' from the specified customer managed policy.

```
aws iam untag-policy \
    --policy-arn {{arn:aws:iam::123456789012:policy/billing-access}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [UntagPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/untag-policy.html) in *AWS CLI Command Reference*.

## untag-role

<a name="iam_UntagRole_cli_topic"></a>

The following code example shows how to use untag-role.

AWS CLI
To remove a tag from a role
The following untag-role example removes any tag with the key name 'Department' from the specified role.

```
aws iam untag-role \
    --role-name {{my-role}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [UntagRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/untag-role.html) in *AWS CLI Command Reference*.

## untag-saml-provider

<a name="iam_UntagSamlProvider_cli_topic"></a>

The following code example shows how to use untag-saml-provider.

AWS CLI
To remove a tag from a SAML provider
The following untag-saml-provider example removes any tag with the key name 'Department' from the specified SAML provider.

```
aws iam untag-saml-provider \
    --saml-provider-arn {{arn:aws:iam::123456789012:saml-provider/ADFS}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [UntagSamlProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/untag-saml-provider.html) in *AWS CLI Command Reference*.

## untag-server-certificate

<a name="iam_UntagServerCertificate_cli_topic"></a>

The following code example shows how to use untag-server-certificate.

AWS CLI
To remove a tag from a server certificate
The following untag-server-certificate example removes any tag with the key name 'Department' from the specified server certificate.

```
aws iam untag-server-certificate \
    --server-certificate-name {{ExampleCertificate}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [UntagServerCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/untag-server-certificate.html) in *AWS CLI Command Reference*.

## untag-user

<a name="iam_UntagUser_cli_topic"></a>

The following code example shows how to use untag-user.

AWS CLI
To remove a tag from a user
The following untag-user example removes any tag with the key name 'Department' from the specified user.

```
aws iam untag-user \
    --user-name {{alice}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [UntagUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/untag-user.html) in *AWS CLI Command Reference*.
