---
title: "Amazon Cognito Identity Provider examples using AWS CLI: describe-risk-configuration (cont. 2)"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Cognito Identity Provider examples using AWS CLI: describe-risk-configuration (cont. 2)."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-23.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-cognito-identity-provider-code-examples-25.md
---

# Amazon Cognito Identity Provider examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_cognito-identity-provider_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Cognito Identity Provider examples using AWS CLI: describe-risk-configuration (cont. 2).

## describe-risk-configuration (cont. 2)

For more information, see [Advanced security with threat protection](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-threat-protection.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DescribeRiskConfiguration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/describe-risk-configuration.html) in *AWS CLI Command Reference*.

## describe-user-import-job

<a name="cognito-identity-provider_DescribeUserImportJob_cli_topic"></a>

The following code example shows how to use describe-user-import-job.

AWS CLI
To describe a user import job
The following describe-user-import-job example describes a user import job.

```
aws cognito-idp describe-user-import-job \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --job-id {{import-TZqNQvDRnW}}
```
Output:

```
{
    "UserImportJob": {
        "JobName": "import-Test1",
        "JobId": "import-TZqNQvDRnW",
        "UserPoolId": "us-west-2_aaaaaaaaa",
        "PreSignedUrl": "PRE_SIGNED URL",
        "CreationDate": 1548271708.512,
        "Status": "Created",
        "CloudWatchLogsRoleArn": "arn:aws:iam::123456789012:role/CognitoCloudWatchLogsRole",
        "ImportedUsers": 0,
        "SkippedUsers": 0,
        "FailedUsers": 0
    }
}
```
For more information, see [Importing users into user pools from a CSV file](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-using-import-tool.html) in the *Amazon Cognito Developer Guide*.
+  For API details, see [DescribeUserImportJob](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/cognito-idp/describe-user-import-job.html) in *AWS CLI Command Reference*.

## describe-user-pool-client

<a name="cognito-identity-provider_DescribeUserPoolClient_cli_topic"></a>

The following code example shows how to use describe-user-pool-client.

AWS CLI
To describe a user pool client
The following describe-user-pool-client example describes a user pool client.

```
aws cognito-idp describe-user-pool-client \
    --user-pool-id {{us-west-2_aaaaaaaaa}} \
    --client-id {{38fjsnc484p94kpqsnet7mpld0}}
```
Output:

## describe-user-pool-client (cont. 1)

```
{
    "UserPoolClient": {
        "UserPoolId": "us-west-2_aaaaaaaaa",
        "ClientName": "MyApp",
        "ClientId": "38fjsnc484p94kpqsnet7mpld0",
        "ClientSecret": "CLIENT_SECRET",
        "LastModifiedDate": 1548108676.163,
        "CreationDate": 1548108676.163,
        "RefreshTokenValidity": 30,
        "ReadAttributes": [
            "address",
            "birthdate",
            "custom:CustomAttr1",
            "custom:CustomAttr2",
            "email",
            "email_verified",
            "family_name",
            "gender",
            "given_name",
            "locale",
            "middle_name",
            "name",
            "nickname",
            "phone_number",
            "phone_number_verified",
            "picture",
            "preferred_username",
            "profile",
            "updated_at",
            "website",
            "zoneinfo"
        ],
        "WriteAttributes": [
            "address",
            "birthdate",
            "custom:CustomAttr1",
            "custom:CustomAttr2",
            "email",
            "family_name",
            "gender",
            "given_name",
            "locale",
            "middle_name",
            "name",
            "nickname",
            "phone_number",
            "picture",
            "preferred_username",
            "profile",
            "updated_at",
            "website",
            "zoneinfo"
        ],
        "ExplicitAuthFlows": [
            "ADMIN_NO_SRP_AUTH",
            "USER_PASSWORD_AUTH"
        ],
        "AllowedOAuthFlowsUserPoolClient": false
    }
}
```
For more information, see [Application-specific settings with app clients](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-client-apps.html) in the *Amazon Cognito Developer Guide*.
