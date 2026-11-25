---
title: "Amazon Chime examples using AWS CLI: create-phone-number-order"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI: create-phone-number-order."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-3.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-5.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI: create-phone-number-order.

## create-phone-number-order

<a name="chime_CreatePhoneNumberOrder_cli_topic"></a>

The following code example shows how to use create-phone-number-order.

AWS CLI
To create a phone number order
The following create-phone-number-order example creates a phone number order for the specified phone numbers.

```
aws chime create-phone-number-order \
    --product-type {{VoiceConnector}} \
    --e164-phone-numbers {{"+12065550100"}} {{"+12065550101"}} {{"+12065550102"}}
```
Output:

```
{
    "PhoneNumberOrder": {
        "PhoneNumberOrderId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "ProductType": "VoiceConnector",
        "Status": "Processing",
        "OrderedPhoneNumbers": [
            {
                "E164PhoneNumber": "+12065550100",
                "Status": "Processing"
            },
            {
                "E164PhoneNumber": "+12065550101",
                "Status": "Processing"
            },
            {
                "E164PhoneNumber": "+12065550102",
                "Status": "Processing"
            }
        ],
        "CreatedTimestamp": "2019-08-09T21:35:21.427Z",
        "UpdatedTimestamp": "2019-08-09T21:35:22.408Z"
    }
}
```
For more information, see [Working with Phone Numbers](https://docs.aws.amazon.com/chime/latest/ag/phone-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [CreatePhoneNumberOrder](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/create-phone-number-order.html) in *AWS CLI Command Reference*.

## create-room-membership

<a name="chime_CreateRoomMembership_cli_topic"></a>

The following code example shows how to use create-room-membership.

AWS CLI
To create a room membership
The following create-room-membership example adds the specified user to the chat room as a chat room member.

```
aws chime create-room-membership \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --room-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --member-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE33333}}
```
Output:

```
{
    "RoomMembership": {
        "RoomId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Member": {
            "MemberId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE33333",
            "MemberType": "User",
            "Email": "janed@example.com",
            "FullName": "Jane Doe",
            "AccountId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
        },
        "Role": "Member",
        "InvitedBy": "arn:aws:iam::123456789012:user/alejandro",
        "UpdatedTimestamp": "2019-12-02T22:36:41.969Z"
    }
}
```
For more information, see [Creating a Chat Room](https://docs.aws.amazon.com/chime/latest/ug/chime-chat-room.html) in the *Amazon Chime User Guide*.
+  For API details, see [CreateRoomMembership](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/create-room-membership.html) in *AWS CLI Command Reference*.

## create-room

<a name="chime_CreateRoom_cli_topic"></a>

The following code example shows how to use create-room.

AWS CLI
To create a chat room
The following create-room example creates a chat room for the specified Amazon Chime account.

```
aws chime create-room \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --name {{chatRoom}}
```
Output:

```
{
    "Room": {
        "RoomId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE22222",
        "Name": "chatRoom",
        "AccountId": "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
        "CreatedBy": "arn:aws:iam::123456789012:user/alejandro",
        "CreatedTimestamp": "2019-12-02T22:29:31.549Z",
        "UpdatedTimestamp": "2019-12-02T22:29:31.549Z"
    }
}
```
For more information, see [Creating a Chat Room](https://docs.aws.amazon.com/chime/latest/ug/chime-chat-room.html) in the *Amazon Chime User Guide*.
+  For API details, see [CreateRoom](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/create-room.html) in *AWS CLI Command Reference*.
