---
title: "Amazon Chime examples using AWS CLI: batch-update-user"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI: batch-update-user."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-4.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI: batch-update-user.

## batch-update-user

<a name="chime_BatchUpdateUser_cli_topic"></a>

The following code example shows how to use batch-update-user.

AWS CLI
To update multiple users in a single command
The following batch-update-user example updates the LicenseType for each of the listed users in the specified Amazon Chime account.

```
aws chime batch-update-user \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --update-user-request-items {{"UserId=a1b2c3d4-5678-90ab-cdef-EXAMPLE22222,LicenseType=Basic"}} {{"UserId=a1b2c3d4-5678-90ab-cdef-EXAMPLE33333,LicenseType=Basic"}}
```
Output:

```
{
    "UserErrors": []
}
```
For more information, see [Managing user permissions and access](https://docs.aws.amazon.com/chime/latest/ag/manage-access.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [BatchUpdateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/batch-update-user.html) in *AWS CLI Command Reference*.

## create-account

<a name="chime_CreateAccount_cli_topic"></a>

The following code example shows how to use create-account.

AWS CLI
To create an account
The following create-account example creates an Amazon Chime account under the administrator's AWS account.

```
aws chime create-account \
    --name {{MyChimeAccount}}
```
Output:

```
{
    "Account": {
        "AwsAccountId": "123456789012",
        "AccountId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "Name": "MyChimeAccount",
        "AccountType": "Team",
        "CreatedTimestamp": "2019-01-04T17:11:22.003Z",
        "DefaultLicense": "Pro",
        "SupportedLicenses": [
            "Basic",
            "Pro"
        ],
        "SigninDelegateGroups": [
            {
                "GroupName": "myGroup"
            }
        ]
    }
}
```
For more information, see [Getting started](https://docs.aws.amazon.com/chime/latest/ag/getting-started.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [CreateAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/create-account.html) in *AWS CLI Command Reference*.

## create-bot

<a name="chime_CreateBot_cli_topic"></a>

The following code example shows how to use create-bot.

AWS CLI
To create an Amazon Chime bot
The following create-bot example creates a bot for the specified Amazon Chime Enterprise account.

```
aws chime create-bot \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --display-name {{"myBot"}} \
    --domain {{"example.com"}}
```
Output:

```
{
    "Bot": {
        "BotId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "UserId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "DisplayName": "myBot (Bot)",
        "BotType": "ChatBot",
        "Disabled": false,
        "CreatedTimestamp": "2019-09-09T18:05:56.749Z",
        "UpdatedTimestamp": "2019-09-09T18:05:56.749Z",
        "BotEmail": "myBot-chimebot@example.com",
        "SecurityToken": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
    }
}
```
For more information, see [Step 1: Integrate a chatbot with Amazon Chime](https://docs.aws.amazon.com/chime/latest/ag/integrate-bots.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [CreateBot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/create-bot.html) in *AWS CLI Command Reference*.
