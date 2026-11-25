---
title: "Amazon Chime examples using AWS CLI: update-room"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI: update-room."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-17.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI: update-room.

## update-room

<a name="chime_UpdateRoom_cli_topic"></a>

The following code example shows how to use update-room.

AWS CLI
To update a chat room
The following update-room example modifies the name of the specified chat room.

```
aws chime update-room \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --room-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --name {{teamRoom}}
```
Output:

```
{
    "Room": {
        "RoomId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Name": "teamRoom",
        "AccountId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreatedBy": "arn:aws:iam::123456789012:user/alejandro",
        "CreatedTimestamp": "2019-12-02T22:29:31.549Z",
        "UpdatedTimestamp": "2019-12-02T22:33:19.310Z"
    }
}
```
For more information, see [Creating a Chat Room](https://docs.aws.amazon.com/chime/latest/ug/chime-chat-room.html) in the *Amazon Chime User Guide*.
+  For API details, see [UpdateRoom](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/update-room.html) in *AWS CLI Command Reference*.

## update-user-settings

<a name="chime_UpdateUserSettings_cli_topic"></a>

The following code example shows how to use update-user-settings.

AWS CLI
To update user settings
The following update-user-settings example enables the specified user to make inbound and outbound calls and send and receive SMS messages.

```
aws chime update-user-settings \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --user-settings {{"Telephony={InboundCalling=true,OutboundCalling=true,SMS=true}"}}
```
This command produces no output.
For more information, see [Managing phone numbers in Amazon Chime](https://docs.aws.amazon.com/chime/latest/ag/phone-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [UpdateUserSettings](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/update-user-settings.html) in *AWS CLI Command Reference*.

## update-user

<a name="chime_UpdateUser_cli_topic"></a>

The following code example shows how to use update-user.

AWS CLI
To update user details
The following update-user example updates the specified details for the specified user.

```
aws chime update-user \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --license-type {{"Basic"}}
```
Output:

```
{
    "User": {
        "UserId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222"
    }
}
```
For more information, see [Managing user permissions and access](https://docs.aws.amazon.com/chime/latest/ag/manage-access.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [UpdateUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/update-user.html) in *AWS CLI Command Reference*.
