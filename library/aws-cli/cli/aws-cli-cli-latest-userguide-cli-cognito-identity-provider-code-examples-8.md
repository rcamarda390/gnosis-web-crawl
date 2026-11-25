---
title: "Amazon Cognito Identity Provider examples using AWS CLI: admin-respond-to-auth-challenge"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: admin-respond-to-auth-challenge."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-7.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-9.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: admin-respond-to-auth-challenge.

## admin-respond-to-auth-challenge

<a name="cognito-identity-provider_AdminRespondToAuthChallenge_cli_topic"></a>

The following code example shows how to use admin-respond-to-auth-challenge.

AWS CLI
To respond to an authentication challenge
The following admin-respond-to-auth-challenge example provides a TOTP MFA code for diego@example.com and completes sign-in. This user pool has device remembering turned on, so the authentication result also returns a new device key. There are many ways to respond to different authentication challenges, depending on your authentication flow, user pool configuration, and user settings.

```
aws cognito-idp admin-respond-to-auth-challenge \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --client-id {{1example23456789}} \
    --challenge-name {{SOFTWARE_TOKEN_MFA}} \
    --challenge-responses {{USERNAME=diego@example.com,SOFTWARE_TOKEN_MFA_CODE=000000}} \
    --session {{AYABeEXAMPLEsessionToken}}
```
Output:

```
{
    "ChallengeParameters": {},
    "AuthenticationResult": {
        "AccessToken": "eyJra456defEXAMPLE",
        "ExpiresIn": 3600,
        "TokenType": "Bearer",
        "RefreshToken": "eyJra123abcEXAMPLE",
        "IdToken": "eyJra789ghiEXAMPLE",
        "NewDeviceMetadata": {
            "DeviceKey": "us-west-2_a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "DeviceGroupKey": "-ExAmPlE1"
        }
    }
}
```
For more information, see [Admin authentication flow](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminRespondToAuthChallenge](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-respond-to-auth-challenge.html) in *AWS CLI Command Reference*.

## admin-set-user-mfa-preference

<a name="cognito-identity-provider_AdminSetUserMfaPreference_cli_topic"></a>

The following code example shows how to use admin-set-user-mfa-preference.

AWS CLI
To set the user MFA preference
The following admin-set-user-mfa-preference example sets the SMS MFA preference for username diego@example.com.

```
aws cognito-idp admin-set-user-mfa-preference \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --username {{diego@example.com}} \
    --sms-mfa-settings {{Enabled=false,PreferredMfa=false}}
```
This command produces no output.
For more information, see [Adding MFA to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminSetUserMfaPreference](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-set-user-mfa-preference.html) in *AWS CLI Command Reference*.

## admin-set-user-password

<a name="cognito-identity-provider_AdminSetUserPassword_cli_topic"></a>

The following code example shows how to use admin-set-user-password.

AWS CLI
To set a user password as an admin
The following admin-set-user-password example permanently sets the password for diego@example.com.

```
aws cognito-idp admin-set-user-password \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --username {{diego@example.com}} \
    --password {{MyExamplePassword1!}} \
    --permanent
```
This command produces no output.
For more information, see [Passwords, password recovery, and password policies](https://docs.aws.amazon.com/cognito/latest/developerguide/managing-users-passwords.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [AdminSetUserPassword](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/admin-set-user-password.html) in *AWS CLI Command Reference*.
