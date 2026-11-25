---
title: "IAM examples using AWS CLI: tag-server-certificate"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: tag-server-certificate."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-52.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-54.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: tag-server-certificate.

## tag-server-certificate

<a name="iam_TagServerCertificate_cli_topic"></a>

The following code example shows how to use tag-server-certificate.

AWS CLI
To add a tag to a server certificate
The following tag-server-certificate example adds a tag with a Department name to the specified server certificate.

```
aws iam tag-server-certificate \
    --server-certificate-name {{ExampleCertificate}} \
    --tags '{{[{"Key": "Department", "Value": "Accounting"}]}}'
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [TagServerCertificate](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/tag-server-certificate.html) in *AWS CLI Command Reference*.

## tag-user

<a name="iam_TagUser_cli_topic"></a>

The following code example shows how to use tag-user.

AWS CLI
To add a tag to a user
The following tag-user example adds a tag with the associated Department to the specified user.

```
aws iam tag-user \
    --user-name {{alice}} \
    --tags '{{{"Key": "Department", "Value": "Accounting"}}}'
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [TagUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/tag-user.html) in *AWS CLI Command Reference*.

## untag-instance-profile

<a name="iam_UntagInstanceProfile_cli_topic"></a>

The following code example shows how to use untag-instance-profile.

AWS CLI
To remove a tag from an instance profile
The following untag-instance-profile example removes any tag with the key name 'Department' from the specified instance profile.

```
aws iam untag-instance-profile \
    --instance-profile-name {{deployment-role}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [UntagInstanceProfile](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/untag-instance-profile.html) in *AWS CLI Command Reference*.

## untag-mfa-device

<a name="iam_UntagMfaDevice_cli_topic"></a>

The following code example shows how to use untag-mfa-device.

AWS CLI
To remove a tag from an MFA device
The following untag-mfa-device example removes any tag with the key name 'Department' from the specified MFA device.

```
aws iam untag-mfa-device \
    --serial-number {{arn:aws:iam::123456789012:mfa/alice}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [UntagMfaDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/untag-mfa-device.html) in *AWS CLI Command Reference*.

## untag-open-id-connect-provider

<a name="iam_UntagOpenIdConnectProvider_cli_topic"></a>

The following code example shows how to use untag-open-id-connect-provider.

AWS CLI
To remove a tag from an OIDC identity provider
The following untag-open-id-connect-provider example removes any tag with the key name 'Department' from the specified OIDC identity provider.

```
aws iam untag-open-id-connect-provider \
    --open-id-connect-provider-arn {{arn:aws:iam::123456789012:oidc-provider/server.example.com}} \
    --tag-keys {{Department}}
```
This command produces no output.
For more information, see [Tagging IAM resources](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html) in the *AWS IAM User Guide*.
+  For API details, see [UntagOpenIdConnectProvider](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/untag-open-id-connect-provider.html) in *AWS CLI Command Reference*.
