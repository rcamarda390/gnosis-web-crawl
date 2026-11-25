---
title: "Amazon Cognito Identity Provider examples using AWS CLI: update-user-pool (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: update-user-pool (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-60.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: update-user-pool (cont. 2).

## update-user-pool (cont. 2)

This command produces no output.
For more information, see [Updating user pool configuration](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-updating.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [UpdateUserPool](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/update-user-pool.html) in *AWS CLI Command Reference*.

## verify-software-token

<a name="cognito-identity-provider_VerifySoftwareToken_cli_topic"></a>

The following code example shows how to use verify-software-token.

AWS CLI
To confirm registration of a TOTP authenticator
The following verify-software-token example completes TOTP registration for the current user.

```
aws cognito-idp verify-software-token \
    --access-token {{eyJra456defEXAMPLE}} \
    --user-code {{123456}}
```
Output:

```
{
    "Status": "SUCCESS"
}
```
For more information, see [Adding MFA to a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-mfa.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [VerifySoftwareToken](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/verify-software-token.html) in *AWS CLI Command Reference*.

## verify-user-attribute

<a name="cognito-identity-provider_VerifyUserAttribute_cli_topic"></a>

The following code example shows how to use verify-user-attribute.

AWS CLI
To verify an attribute change
The following verify-user-attribute example verifies a change to the current user's email attribute.

```
aws cognito-idp verify-user-attribute \
    --access-token {{eyJra456defEXAMPLE}} \
    --attribute-name {{email}} \
    --code {{123456}}
```
This command produces no output.
For more information, see [Configuring email or phone verification](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-email-phone-verification.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [VerifyUserAttribute](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/verify-user-attribute.html) in *AWS CLI Command Reference*.
