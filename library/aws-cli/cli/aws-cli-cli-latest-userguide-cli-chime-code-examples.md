---
title: "Amazon Chime examples using AWS CLI"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon Chime examples using AWS CLI."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-chime-code-examples-2.md
---

# Amazon Chime examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_chime_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon Chime examples using AWS CLI.

The following code examples show you how to perform actions and implement common scenarios by using the AWS Command Line Interface with Amazon Chime.

*Actions* are code excerpts from larger programs and must be run in context. While actions show you how to call individual service functions, you can see actions in context in their related scenarios.

Each example includes a link to the complete source code, where you can find instructions on how to set up and run the code in context.

Topics
+ Actions

## Actions

<a name="actions"></a>

## associate-phone-number-with-user

<a name="chime_AssociatePhoneNumberWithUser_cli_topic"></a>

The following code example shows how to use associate-phone-number-with-user.

AWS CLI
To associate a phone number with a user
The following associate-phone-number-with-user example associates the specified phone number with a user.

```
aws chime associate-phone-number-with-user \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --user-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --e164-phone-number {{"+12065550100"}}
```
This command produces no output.
For more information, see [Assigning Amazon Chime Business Calling phone numbers](https://docs.aws.amazon.com/chime/latest/ag/assign-cbc-numbers.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [AssociatePhoneNumberWithUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/associate-phone-number-with-user.html) in *AWS CLI Command Reference*.

## associate-signin-delegate-groups-with-account

<a name="chime_AssociateSigninDelegateGroupsWithAccount_cli_topic"></a>

The following code example shows how to use associate-signin-delegate-groups-with-account.

AWS CLI
To associate sign-in delegate groups
The following associate-signin-delegate-groups-with-account example associates the specified sign-in delegate group with the specified Amazon Chime account.

```
aws chime associate-signin-delegate-groups-with-account \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --signin-delegate-groups {{GroupName=my_users}}
```
This command produces no output.
For more information, see [Managing User Access and Permissions](https://docs.aws.amazon.com/chime/latest/ag/manage-access.html) in the *Amazon Chime Administration Guide*.
+  For API details, see [AssociateSigninDelegateGroupsWithAccount](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/associate-signin-delegate-groups-with-account.html) in *AWS CLI Command Reference*.

## batch-create-room-membership

<a name="chime_BatchCreateRoomMembership_cli_topic"></a>

The following code example shows how to use batch-create-room-membership.

AWS CLI
To create multiple room memberships
The following batch-create-room-membership example adds multiple users to a chat room as chat room members. It also assigns administrator and member roles to the users.

```
aws chime batch-create-room-membership \
    --account-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE11111}} \
    --room-id {{a1b2c3d4-5678-90ab-cdef-EXAMPLE22222}} \
    --membership-item-list {{"MemberId=a1b2c3d4-5678-90ab-cdef-EXAMPLE33333,Role=Administrator"}} {{"MemberId=a1b2c3d4-5678-90ab-cdef-EXAMPLE44444,Role=Member"}}
```
Output:

```
{
    "Errors": []
}
```
For more information, see [Creating a Chat Room](https://docs.aws.amazon.com/chime/latest/ug/chime-chat-room.html) in the *Amazon Chime User Guide*.
+  For API details, see [BatchCreateRoomMembership](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/chime/batch-create-room-membership.html) in *AWS CLI Command Reference*.
