---
title: "Amazon Chime examples using AWS CLI: create-user"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI: create-user."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-6.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI: create-user.

## create-user

<a name="chime_CreateUser_cli_topic"></a>

The following code example shows how to use create-user.

AWS CLI
To create a user profile for a shared device
The following create-user example creates a shared device profile for the specified email address.

```
aws chime create-user \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --email {{roomdevice@example.com}} \
    --user-type {{SharedDevice}}
```
Output:

```
{
    "User": {
        "UserId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "AccountId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "PrimaryEmail": "roomdevice@example.com",
        "DisplayName": "Room Device",
        "LicenseType": "Pro",
        "UserType": "SharedDevice",
        "UserRegistrationStatus": "Registered",
        "RegisteredOn": "2020-01-15T22:38:09.806Z",
        "AlexaForBusinessMetadata": {
            "IsAlexaForBusinessEnabled": false
        }
    }
}
```
For more information, see [Adding users](https://docs.aws.amazon.com/chime/latest/ag/adding-users.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [CreateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/create-user.html) in *AWS CLI Command Reference*.

## delete-account

<a name="chime_DeleteAccount_cli_topic"></a>

The following code example shows how to use delete-account.

AWS CLI
To delete an account
The following delete-account example deletes the specified account.

```
aws chime delete-account \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}}
```
This command produces no output.
For more information, see [Deleting your account](https://docs.aws.amazon.com/chime/latest/ag/enterprise-account.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [DeleteAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/delete-account.html) in *AWS CLI Command Reference*.

## delete-phone-number

<a name="chime_DeletePhoneNumber_cli_topic"></a>

The following code example shows how to use delete-phone-number.

AWS CLI
To delete a phone number
The following delete-phone-number example moves the specified phone number into the deletion queue.

```
aws chime delete-phone-number \
    --phone-number-id {{"+12065550100"}}
```
This command produces no output.
For more information, see [Working with Phone Numbers](https://docs.aws.amazon.com/chime/latest/ag/phone-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [DeletePhoneNumber](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/delete-phone-number.html) in *AWS CLI Command Reference*.

## delete-room-membership

<a name="chime_DeleteRoomMembership_cli_topic"></a>

The following code example shows how to use delete-room-membership.

AWS CLI
To remove a user as a member of a chat room
The following delete-room-membership example removes the specified member from the specified chat room.

```
aws chime delete-room-membership \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --room-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --member-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
This command produces no output.
For more information, see [Creating a Chat Room](https://docs.aws.amazon.com/chime/latest/ug/chime-chat-room.html) in the *Amazon Chime User Guide*.
+  For API details, see [DeleteRoomMembership](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/delete-room-membership.html) in *AWS CLI Command Reference*.
