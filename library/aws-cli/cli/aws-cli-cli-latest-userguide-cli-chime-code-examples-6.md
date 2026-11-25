---
title: "Amazon Chime examples using AWS CLI: delete-room"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI: delete-room."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-5.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-7.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI: delete-room.

## delete-room

<a name="chime_DeleteRoom_cli_topic"></a>

The following code example shows how to use delete-room.

AWS CLI
To delete a chat room
The following delete-room example deletes the specified chat room and removes the chat room memberships.

```
aws chime delete-room \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --room-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
This command produces no output.
For more information, see [Creating a Chat Room](https://docs.aws.amazon.com/chime/latest/ug/chime-chat-room.html) in the *Amazon Chime User Guide*.
+  For API details, see [DeleteRoom](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/delete-room.html) in *AWS CLI Command Reference*.

## disassociate-phone-number-from-user

<a name="chime_DisassociatePhoneNumberFromUser_cli_topic"></a>

The following code example shows how to use disassociate-phone-number-from-user.

AWS CLI
To disassociate a phone number from a user
The following disassociate-phone-number-from-user example disassociates a phone number from the specified user.

```
aws chime disassociate-phone-number-from-user \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}}
```
This command produces no output.
For more information, see [Unassigning Amazon Chime Business Calling phone numbers](https://docs.aws.amazon.com/chime/latest/ag/unassign-cbc-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [DisassociatePhoneNumberFromUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/disassociate-phone-number-from-user.html) in *AWS CLI Command Reference*.

## disassociate-signin-delegate-groups-from-account

<a name="chime_DisassociateSigninDelegateGroupsFromAccount_cli_topic"></a>

The following code example shows how to use disassociate-signin-delegate-groups-from-account.

AWS CLI
To disassociate sign-in delegate groups
The following disassociate-signin-delegate-groups-from-account example disassociates the specified sign-in delegate group from the specified Amazon Chime account.

```
aws chime disassociate-signin-delegate-groups-from-account \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --group-names {{"my_users"}}
```
This command produces no output.
For more information, see [Managing User Access and Permissions](https://docs.aws.amazon.com/chime/latest/ag/manage-access.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [DisassociateSigninDelegateGroupsFromAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/disassociate-signin-delegate-groups-from-account.html) in *AWS CLI Command Reference*.

## get-account-settings

<a name="chime_GetAccountSettings_cli_topic"></a>

The following code example shows how to use get-account-settings.

AWS CLI
To retrieve settings for an account
The following get-account-settings example retrieves the account settings for the specified account.

```
aws chime get-account-settings \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
Output:

```
{
    "AccountSettings": {
        "DisableRemoteControl": false,
        "EnableDialOut": false
    }
}
```
For more information, see [Managing your Amazon Chime accounts](https://docs.aws.amazon.com/chime/latest/ag/manage-chime-account.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [GetAccountSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/get-account-settings.html) in *AWS CLI Command Reference*.
