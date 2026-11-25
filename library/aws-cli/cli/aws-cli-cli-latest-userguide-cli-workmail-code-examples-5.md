---
title: "Amazon WorkMail examples using AWS CLI: disassociate-delegate-from-resource"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI: disassociate-delegate-from-resource."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-4.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-6.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI: disassociate-delegate-from-resource.

## disassociate-delegate-from-resource

<a name="workmail_DisassociateDelegateFromResource_cli_topic"></a>

The following code example shows how to use disassociate-delegate-from-resource.

AWS CLI
To remove a member from a resource
The following disassociate-delegate-from-resource example removes the specified member from a resource.

```
aws workmail disassociate-delegate-from-resource \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --resource-id {{r-68bf2d3b1c0244aab7264c24b9217443}} \
    --entity-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
This command produces no output.
For more information, see [Editing resource details](https://docs.aws.amazon.com/workmail/latest/adminguide/edit_resource.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DisassociateDelegateFromResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/disassociate-delegate-from-resource.html) in *AWS CLI Command Reference*.

## disassociate-member-from-group

<a name="workmail_DisassociateMemberFromGroup_cli_topic"></a>

The following code example shows how to use disassociate-member-from-group.

AWS CLI
To remove a member from a group
The following disassociate-member-from-group example removes the specified member from a group.

```
aws workmail disassociate-member-from-group \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --group-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}} \
    --member-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
This command produces no output.
For more information, see [Removing members from a group](https://docs.aws.amazon.com/workmail/latest/adminguide/remove-group-users.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DisassociateMemberFromGroup](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/disassociate-member-from-group.html) in *AWS CLI Command Reference*.

## get-access-control-effect

<a name="workmail_GetAccessControlEffect_cli_topic"></a>

The following code example shows how to use get-access-control-effect.

AWS CLI
To get the effect of access control rules
The following get-access-control-effect example retrieves the effect of the specified Amazon WorkMail organization's access control rules for the specified IP address, access protocol action, and user ID.

```
aws workmail get-access-control-effect \
    --organization-id {{m-n1pq2345678r901st2u3vx45x6789yza}} \
    --ip-address {{"192.0.2.0"}} \
    --action {{"WindowsOutlook"}} \
    --user-id {{"S-1-1-11-1111111111-2222222222-3333333333-3333"}}
```
Output:

```
{
    "Effect": "DENY",
    "MatchedRules": [
        "myRule"
    ]
}
```
For more information, see [Working with Access Control Rules](https://docs.aws.amazon.com/workmail/latest/adminguide/access-rules.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [GetAccessControlEffect](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/get-access-control-effect.html) in *AWS CLI Command Reference*.

## get-mailbox-details

<a name="workmail_GetMailboxDetails_cli_topic"></a>

The following code example shows how to use get-mailbox-details.

AWS CLI
To get a user's mailbox details
The following get-mailbox-details example retrieves details about the specified user's mailbox.

```
aws workmail get-mailbox-details \
    --organization-id {{m-n1pq2345678r901st2u3vx45x6789yza}} \
    --user-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
Output:

```
{
    "MailboxQuota": 51200,
    "MailboxSize": 0.03890800476074219
}
```
For more information, see [Working with users](https://docs.aws.amazon.com/workmail/latest/adminguide/users_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [GetMailboxDetails](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/get-mailbox-details.html) in *AWS CLI Command Reference*.
