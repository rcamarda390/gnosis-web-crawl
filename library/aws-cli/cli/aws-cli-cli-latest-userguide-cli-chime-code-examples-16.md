---
title: "Amazon Chime examples using AWS CLI: update-account"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI: update-account."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-15.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-17.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI: update-account.

## update-account

<a name="chime_UpdateAccount_cli_topic"></a>

The following code example shows how to use update-account.

AWS CLI
To update an account
The following update-account example updates the specified account name.

```
aws chime update-account \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --name {{MyAccountName}}
```
Output:

```
{
    "Account": {
        "AwsAccountId": "123456789012",
        "AccountId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "Name": "MyAccountName",
        "AccountType": "Team",
        "CreatedTimestamp": "2018-09-04T21:44:22.292Z",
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
For more information, see [Renaming Your Account](https://docs.aws.amazon.com/chime/latest/ag/rename-account.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [UpdateAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/update-account.html) in *AWS CLI Command Reference*.

## update-bot

<a name="chime_UpdateBot_cli_topic"></a>

The following code example shows how to use update-bot.

AWS CLI
To update a bot
The following update-bot example updates the status of the specified bot to stop it from running.

```
aws chime update-bot \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --bot-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --disabled
```
Output:

```
{
    "Bot": {
        "BotId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "UserId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "DisplayName": "myBot (Bot)",
        "BotType": "ChatBot",
        "Disabled": true,
        "CreatedTimestamp": "2019-09-09T18:05:56.749Z",
        "UpdatedTimestamp": "2019-09-09T18:05:56.749Z",
        "BotEmail": "myBot-chimebot@example.com",
        "SecurityToken": "je7MtGbClwBF/2Zp9Utk/h3yCo8nvbEXAMPLEKEY"
    }
}
```
For more information, see [Update chatbots](https://docs.aws.amazon.com/chime/latest/ag/update-bots.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [UpdateBot](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/update-bot.html) in *AWS CLI Command Reference*.

## update-global-settings

<a name="chime_UpdateGlobalSettings_cli_topic"></a>

The following code example shows how to use update-global-settings.

AWS CLI
To update global settings
The following update-global-settings example updates the S3 bucket used to store call detail records for Amazon Chime Business Calling and Amazon Chime Voice Connectors associated with the administrator's AWS account.

```
aws chime update-global-settings \
    --business-calling CdrBucket="s3bucket" \
    --voice-connector CdrBucket="s3bucket"
```
This command produces no output.
For more information, see [Managing Global Settings](https://docs.aws.amazon.com/chime/latest/ag/manage-global.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [UpdateGlobalSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/update-global-settings.html) in *AWS CLI Command Reference*.

## update-phone-number-settings

<a name="chime_UpdatePhoneNumberSettings_cli_topic"></a>

The following code example shows how to use update-phone-number-settings.

AWS CLI
To update an outbound calling name
The following update-phone-number-settings example updates the default outbound calling name for the administrator's AWS account.

```
aws chime update-phone-number-settings \
    --calling-name {{"myName"}}
```
This command produces no output.
For more information, see [Working with Phone Numbers](https://docs.aws.amazon.com/chime/latest/ag/phone-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [UpdatePhoneNumberSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/update-phone-number-settings.html) in *AWS CLI Command Reference*.
