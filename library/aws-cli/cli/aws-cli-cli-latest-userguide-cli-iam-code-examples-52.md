---
title: "IAM examples using AWS CLI: tag-mfa-device"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: tag-mfa-device."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-51.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-53.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: tag-mfa-device.

## tag-mfa-device

<a name="iam_TagMfaDevice_cli_topic"></a>

The following code example shows how to use tag-mfa-device.

AWS CLI
To add a tag to an MFA device
The following tag-mfa-device example adds a tag with a Department name to the specified MFA device.

```
aws iam tag-mfa-device \
    --serial-number {{arn:aws:iam::123456789012:mfa/alice}} \
    --tags '{{[{"Key": "Department", "Value": "Accounting"}]}}'
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [TagMfaDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/tag-mfa-device.html) in *AWS CLI Command Reference*.

## tag-open-id-connect-provider

<a name="iam_TagOpenIdConnectProvider_cli_topic"></a>

The following code example shows how to use tag-open-id-connect-provider.

AWS CLI
To add a tag to an OpenID Connect (OIDC)-compatible identity provider
The following tag-open-id-connect-provider example adds a tag with a Department name to the specified OIDC identity provider.

```
aws iam tag-open-id-connect-provider \
    --open-id-connect-provider-arn {{arn:aws:iam::123456789012:oidc-provider/server.example.com}} \
    --tags '{{[{"Key": "Department", "Value": "Accounting"}]}}'
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [TagOpenIdConnectProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/tag-open-id-connect-provider.html) in *AWS CLI Command Reference*.

## tag-policy

<a name="iam_TagPolicy_cli_topic"></a>

The following code example shows how to use tag-policy.

AWS CLI
To add a tag to a customer managed policy
The following tag-policy example adds a tag with a Department name to the specified customer managed policy.

```
aws iam tag-policy \
    --policy-arn {{arn:aws:iam::123456789012:policy/billing-access}} \
    --tags '{{[{"Key": "Department", "Value": "Accounting"}]}}'
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [TagPolicy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/tag-policy.html) in *AWS CLI Command Reference*.

## tag-role

<a name="iam_TagRole_cli_topic"></a>

The following code example shows how to use tag-role.

AWS CLI
To add a tag to a role
The following tag-role example adds a tag with a Department name to the specified role.

```
aws iam tag-role \
    --role-name {{my-role}} \
    --tags '{{{"Key": "Department", "Value": "Accounting"}}}'
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [TagRole](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/tag-role.html) in *AWS CLI Command Reference*.

## tag-saml-provider

<a name="iam_TagSamlProvider_cli_topic"></a>

The following code example shows how to use tag-saml-provider.

AWS CLI
To add a tag to a SAML provider
The following tag-saml-provider example adds a tag with a Department name to the specified SAML provider.

```
aws iam tag-saml-provider \
    --saml-provider-arn {{arn:aws:iam::123456789012:saml-provider/ADFS}} \
    --tags '{{[{"Key": "Department", "Value": "Accounting"}]}}'
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [TagSamlProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/tag-saml-provider.html) in *AWS CLI Command Reference*.
