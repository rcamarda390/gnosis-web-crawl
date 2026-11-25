---
title: "Amazon Cognito Identity Provider examples using AWS CLI: list-web-authn-credentials"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: list-web-authn-credentials."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-38.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-40.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: list-web-authn-credentials.

## list-web-authn-credentials

<a name="cognito-identity-provider_ListWebAuthnCredentials_cli_topic"></a>

The following code example shows how to use list-web-authn-credentials.

AWS CLI
To list passkey credentials
The following list-web-authn-credentials example lists passkey, or WebAuthn, credentials for the current user. They have one registered device.

```
aws cognito-idp list-web-authn-credentials \
    --access-token {{eyJra456defEXAMPLE}}
```
Output:

```
{
    "Credentials": [
        {
            "AuthenticatorAttachment": "cross-platform",
            "CreatedAt": 1736293876.115,
            "CredentialId": "8LApgk4-lNUFHbhm2w6Und7-uxcc8coJGsPxiogvHoItc64xWQc3r4CEXAMPLE",
            "FriendlyCredentialName": "Roaming passkey",
            "RelyingPartyId": "auth.example.com"
        }
    ]
}
```
For more information, see [Passkey sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html#amazon-cognito-user-pools-authentication-flow-methods-passkey) in the *Amazon Cognito Developer Guide*.
+  For API details, see [ListWebAuthnCredentials](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/list-web-authn-credentials.html) in *AWS CLI Command Reference*.

## resend-confirmation-code

<a name="cognito-identity-provider_ResendConfirmationCode_cli_topic"></a>

The following code example shows how to use resend-confirmation-code.

AWS CLI
To resend a confirmation code
The following resend-confirmation-code example sends a confirmation code to the user jane.

```
aws cognito-idp resend-confirmation-code \
    --client-id {{12a3b456c7de890f11g123hijk}} \
    --username {{jane}}
```
Output:

```
{
    "CodeDeliveryDetails": {
        "Destination": "j***@e***.com",
        "DeliveryMedium": "EMAIL",
        "AttributeName": "email"
    }
}
```
For more information, see [Signing up and confirming user accounts](https://docs.aws.amazon.com/cognito/latest/developerguide/signing-up-users-in-your-app.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [ResendConfirmationCode](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/resend-confirmation-code.html) in *AWS CLI Command Reference*.

## respond-to-auth-challenge

<a name="cognito-identity-provider_RespondToAuthChallenge_cli_topic"></a>

The following code example shows how to use respond-to-auth-challenge.

AWS CLI
Example 1: To respond to a NEW\_PASSWORD\_REQUIRED challenge
The following respond-to-auth-challenge example responds to a NEW\_PASSWORD\_REQUIRED challenge that initiate-auth returned. It sets a password for the user jane@example.com.

```
aws cognito-idp respond-to-auth-challenge \
    --client-id {{1example23456789}} \
    --challenge-name {{NEW_PASSWORD_REQUIRED}} \
    --challenge-responses {{USERNAME=jane@example.com,NEW_PASSWORD=ExamplePassword1!}} \
    --session {{AYABeEv5HklEXAMPLEsession}}
```
Output:

```
{
    "ChallengeParameters": {},
    "AuthenticationResult": {
        "AccessToken": "ACCESS_TOKEN",
        "ExpiresIn": 3600,
        "TokenType": "Bearer",
        "RefreshToken": "REFRESH_TOKEN",
        "IdToken": "ID_TOKEN",
        "NewDeviceMetadata": {
            "DeviceKey": "us-west-2_a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
            "DeviceGroupKey": "-wt2ha1Zd"
        }
    }
}
```
For more information, see [Authentication](https://docs.aws.amazon.com/cognito/latest/developerguide/authentication.html) in the *Amazon Cognito Developer Guide*.
Example 2: To respond to a SELECT\_MFA\_TYPE challenge
The following respond-to-auth-challenge example chooses TOTP MFA as the MFA option for the current user. The user was prompted to select an MFA type and will next be prompted to enter their MFA code.

```
aws cognito-idp respond-to-auth-challenge \
    --client-id {{1example23456789}} \
    --session {{AYABeEv5HklEXAMPLEsession}} \
    --challenge-name {{SELECT_MFA_TYPE}} \
    --challenge-responses {{USERNAME=testuser,ANSWER=SOFTWARE_TOKEN_MFA}}
```
Output:
