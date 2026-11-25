---
title: "Amazon Cognito Identity Provider examples using AWS CLI: admin-user-global-sign-out"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: admin-user-global-sign-out."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-9.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-11.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: admin-user-global-sign-out.

## admin-user-global-sign-out

<a name="cognito-identity-provider_AdminUserGlobalSignOut_cli_topic"></a>

The following code example shows how to use admin-user-global-sign-out.

AWS CLI
To sign out a user as an admin
The following admin-user-global-sign-out example signs out the user diego@example.com.

```
aws cognito-idp admin-user-global-sign-out \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --username {{diego@example.com}}
```
This command produces no output.
For more information, see [Authentication with a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminUserGlobalSignOut](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-user-global-sign-out.html) in *AWS CLI Command Reference*.

## associate-software-token

<a name="cognito-identity-provider_AssociateSoftwareToken_cli_topic"></a>

The following code example shows how to use associate-software-token.

AWS CLI
To generate a secret key for an MFA authenticator app
The following associate-software-token example generates a TOTP private key for a user who has signed in and received an access token. The resulting private key can be manually entered into an authenticator app, or applications can render it as a QR code that the user can scan.

```
aws cognito-idp associate-software-token \
    --access-token {{eyJra456defEXAMPLE}}
```
Output:

```
{
    "SecretCode": "QWERTYUIOP123456EXAMPLE"
}
```
For more information, see [TOTP software token MFA](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa-totp.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AssociateSoftwareToken](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/associate-software-token.html) in *AWS CLI Command Reference*.

## change-password

<a name="cognito-identity-provider_ChangePassword_cli_topic"></a>

The following code example shows how to use change-password.

AWS CLI
To change a password
The following change-password example changes a password.

```
aws cognito-idp change-password \
    --previous-password {{OldPassword}} \
    --proposed-password {{NewPassword}} \
    --access-token {{ACCESS_TOKEN}}
```
This command produces no output.
For more information, see [Passwords, account recovery, and password policies](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-users-passwords.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [ChangePassword](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/change-password.html) in *AWS CLI Command Reference*.

## confirm-device

<a name="cognito-identity-provider_ConfirmDevice_cli_topic"></a>

The following code example shows how to use confirm-device.

AWS CLI
To confirm a user device
The following confirm-device example adds a new remembered device for the current user.

```
aws cognito-idp confirm-device \
    --access-token {{eyJra456defEXAMPLE}} \
    --device-key {{us-west-2_a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --device-secret-verifier-config {{PasswordVerifier=TXlWZXJpZmllclN0cmluZw,Salt=TXlTUlBTYWx0}}
```
Output:

```
{
    "UserConfirmationNecessary": false
}
```
For more information, see [Working with user devices in your user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-device-tracking.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [ConfirmDevice](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/confirm-device.html) in *AWS CLI Command Reference*.
