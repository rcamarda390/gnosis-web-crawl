---
title: "Amazon Cognito Identity Provider examples using AWS CLI: start-user-import-job"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: start-user-import-job."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-49.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-51.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: start-user-import-job.

## start-user-import-job

<a name="cognito-identity-provider_StartUserImportJob_cli_topic"></a>

The following code example shows how to use start-user-import-job.

AWS CLI
To start an import job
The following start-user-import-job example starts the requested import job in the requested user pool.

```
aws cognito-idp start-user-import-job \
    --user-pool-id {{us-west-2_EXAMPLE}} \
    --job-id {{import-mAgUtd8PMm}}
```
Output:

```
{
    "UserImportJob": {
        "CloudWatchLogsRoleArn": "arn:aws:iam::123456789012:role/example-cloudwatch-logs-role",
        "CreationDate": 1736442975.904,
        "FailedUsers": 0,
        "ImportedUsers": 0,
        "JobId": "import-mAgUtd8PMm",
        "JobName": "Customer import",
        "PreSignedUrl": "https://aws-cognito-idp-user-import-pdx.s3.us-west-2.amazonaws.com/123456789012/us-west-2_EXAMPLE/import-mAgUtd8PMm?X-Amz-Security-Token=[token]&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Date=20241226T193341Z&X-Amz-SignedHeaders=host%3Bx-amz-server-side-encryption&X-Amz-Expires=899&X-Amz-Credential=[credential]&X-Amz-Signature=[signature]",
        "SkippedUsers": 0,
        "StartDate": 1736443020.081,
        "Status": "Pending",
        "UserPoolId": "us-west-2_EXAMPLE"
    }
}
```
For more information, see [Importing users into a user pool](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-using-import-tool.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [StartUserImportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/start-user-import-job.html) in *AWS CLI Command Reference*.

## start-web-authn-registration

<a name="cognito-identity-provider_StartWebAuthnRegistration_cli_topic"></a>

The following code example shows how to use start-web-authn-registration.

AWS CLI
To get passkey registration information for a signed-in user
The following start-web-authn-registration example generates WebAuthn registration options for the current user.

```
aws cognito-idp start-web-authn-registration \
    --access-token {{eyJra456defEXAMPLE}}
```
Output:

```
{
    "CredentialCreationOptions": {
        "authenticatorSelection": {
            "requireResidentKey": true,
            "residentKey": "required",
            "userVerification": "preferred"
        },
        "challenge": "wxvbDicyqQqvF2EXAMPLE",
        "excludeCredentials": [
            {
                "id": "8LApgk4-lNUFHbhm2w6Und7-uxcc8coJGsPxiogvHoItc64xWQc3r4CEXAMPLE",
                "type": "public-key"
            }
        ],
        "pubKeyCredParams": [
            {
                "alg": -7,
                "type": "public-key"
            },
            {
                "alg": -257,
                "type": "public-key"
            }
        ],
        "rp": {
            "id": "auth.example.com",
            "name": "auth.example.com"
        },
        "timeout": 60000,
        "user": {
            "displayName": "testuser",
            "id": "ZWFhZDAyMTktMjExNy00MzlmLThkNDYtNGRiMjBlNEXAMPLE",
            "name": "testuser"
        }
    }
}
```
For more information, see [Passkey sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html#amazon-cognito-user-pools-authentication-flow-methods-passkey) in the *Amazon Cognito Developer Guide*.
+  For API details, see [StartWebAuthnRegistration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/start-web-authn-registration.html) in *AWS CLI Command Reference*.
