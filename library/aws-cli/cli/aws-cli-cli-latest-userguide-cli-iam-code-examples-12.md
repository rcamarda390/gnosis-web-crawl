---
title: "IAM examples using AWS CLI: create-virtual-mfa-device"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use IAM examples using AWS CLI: create-virtual-mfa-device."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-11.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-iam-code-examples-13.md
---

# IAM examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_iam_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use IAM examples using AWS CLI: create-virtual-mfa-device.

## create-virtual-mfa-device

<a name="iam_CreateVirtualMfaDevice_cli_topic"></a>

The following code example shows how to use create-virtual-mfa-device.

AWS CLI
To create a virtual MFA device
The following create-virtual-mfa-device example creates a new virtual MFA device called BobsMFADevice. It creates a file that contains bootstrap information called QRCode.png and places it in the C:/ directory. The bootstrap method used in this example is QRCodePNG.

```
aws iam create-virtual-mfa-device \
    --virtual-mfa-device-name {{BobsMFADevice}} \
    --outfile {{C:/QRCode.png}} \
    --bootstrap-method {{QRCodePNG}}
```
Output:

```
{
    "VirtualMFADevice": {
        "SerialNumber": "arn:aws:iam::123456789012:mfa/BobsMFADevice"
    }
}
```
For more information, see [Using multi-factor authentication (MFA) in AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) in the *AWS IAM User Guide*.
+  For API details, see [CreateVirtualMfaDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/create-virtual-mfa-device.html) in *AWS CLI Command Reference*.

## deactivate-mfa-device

<a name="iam_DeactivateMfaDevice_cli_topic"></a>

The following code example shows how to use deactivate-mfa-device.

AWS CLI
To deactivate an MFA device
The following deactivate-mfa-device example deactivates the virtual MFA device with the ARN arn:aws:iam::123456789012:mfa/BobsMFADevice that is associated with the user Bob.

```
aws iam deactivate-mfa-device \
    --user-name {{Bob}} \
    --serial-number {{arn:aws:iam::123456789012:mfa/BobsMFADevice}}
```
This command produces no output.
For more information, see [Using multi-factor authentication (MFA) in AWS](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_mfa.html) in the *AWS IAM User Guide*.
+  For API details, see [DeactivateMfaDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/deactivate-mfa-device.html) in *AWS CLI Command Reference*.

## delete-access-key

<a name="iam_DeleteAccessKey_cli_topic"></a>

The following code example shows how to use delete-access-key.

AWS CLI
To delete an access key for an IAM user
The following delete-access-key example deletes the specified access key (access key ID and secret access key) for the IAM user named Bob.

```
aws iam delete-access-key \
    --access-key-id {{AKIDPMS9RO4H3FEXAMPLE}} \
    --user-name {{Bob}}
```
This command produces no output.
To list the access keys defined for an IAM user, use the list-access-keys command.
For more information, see [Managing access keys for IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_access-keys.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteAccessKey](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-access-key.html) in *AWS CLI Command Reference*.

## delete-account-alias

<a name="iam_DeleteAccountAlias_cli_topic"></a>

The following code example shows how to use delete-account-alias.

AWS CLI
To delete an account alias
The following delete-account-alias example removes the alias mycompany for the current account.

```
aws iam delete-account-alias \
    --account-alias {{mycompany}}
```
This command produces no output.
For more information, see [Your AWS account ID and its alias](https://docs.aws.amazon.com/IAM/latest/UserGuide/console_account-alias.html) in the *AWS IAM User Guide*.
+  For API details, see [DeleteAccountAlias](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/iam/delete-account-alias.html) in *AWS CLI Command Reference*.
