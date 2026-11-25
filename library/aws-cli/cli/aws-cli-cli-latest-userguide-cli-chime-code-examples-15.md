---
title: "Amazon Chime examples using AWS CLI: restore-phone-number"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI: restore-phone-number."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-14.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-16.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI: restore-phone-number.

## restore-phone-number

<a name="chime_RestorePhoneNumber_cli_topic"></a>

The following code example shows how to use restore-phone-number.

AWS CLI
To restore a phone number
The following restore-phone-number example restores the specified phone number from the deletion queue.

```
aws chime restore-phone-number \
    --phone-number-id {{"+12065550100"}}
```
Output:

```
{
    "PhoneNumber": {
        "PhoneNumberId": "%2B12065550100",
        "E164PhoneNumber": "+12065550100",
        "Type": "Local",
        "ProductType": "BusinessCalling",
        "Status": "Unassigned",
        "Capabilities": {
            "InboundCall": true,
            "OutboundCall": true,
            "InboundSMS": true,
            "OutboundSMS": true,
            "InboundMMS": true,
            "OutboundMMS": true
        },
        "Associations": [],
        "CreatedTimestamp": "2019-08-09T21:35:21.445Z",
        "UpdatedTimestamp": "2019-08-12T22:06:36.355Z"
    }
}
```
For more information, see [Working with Phone Numbers](https://docs.aws.amazon.com/chime/latest/ag/phone-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [RestorePhoneNumber](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/restore-phone-number.html) in *AWS CLI Command Reference*.

## search-available-phone-numbers

<a name="chime_SearchAvailablePhoneNumbers_cli_topic"></a>

The following code example shows how to use search-available-phone-numbers.

AWS CLI
To search available phone numbers
The following search-available-phone-numbers example searches available phone numbers by area code.

```
aws chime search-available-phone-numbers \
    --area-code {{"206"}}
```
Output:

```
{
    "E164PhoneNumbers": [
        "+12065550100",
        "+12065550101",
        "+12065550102",
        "+12065550103",
        "+12065550104",
        "+12065550105",
        "+12065550106",
        "+12065550107",
        "+12065550108",
        "+12065550109"
    ]
}
```
For more information, see [Working with Phone Numbers](https://docs.aws.amazon.com/chime/latest/ag/phone-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [SearchAvailablePhoneNumbers](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/search-available-phone-numbers.html) in *AWS CLI Command Reference*.

## update-account-settings

<a name="chime_UpdateAccountSettings_cli_topic"></a>

The following code example shows how to use update-account-settings.

AWS CLI
To update the settings for your account
The following update-account-settings example disables the remote control of shared screens for the specified Amazon Chime account.

```
aws chime update-account-settings \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --account-settings {{DisableRemoteControl=true}}
```
This command produces no output.
For more information, see [Managing meeting settings](https://docs.aws.amazon.com/chime/latest/ag/mtg-settings.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [UpdateAccountSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/update-account-settings.html) in *AWS CLI Command Reference*.
