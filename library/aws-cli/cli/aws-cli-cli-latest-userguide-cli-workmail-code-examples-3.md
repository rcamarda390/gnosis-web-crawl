---
title: "Amazon WorkMail examples using AWS CLI: delete-mailbox-permissions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI: delete-mailbox-permissions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-2.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-4.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI: delete-mailbox-permissions.

## delete-mailbox-permissions

<a name="workmail_DeleteMailboxPermissions_cli_topic"></a>

The following code example shows how to use delete-mailbox-permissions.

AWS CLI
To delete mailbox permissions
The following delete-mailbox-permissions example deletes mailbox permissions that were previously granted to a user or group. The entity represents the user that owns the mailbox, and the grantee represents the user or group for whom to delete permissions.

```
aws workmail delete-mailbox-permissions \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --entity-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}} \
    --grantee-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
This command produces no output.
For more information, see [Managing mailbox permissions for users](https://docs.aws.amazon.com/workmail/latest/adminguide/enable_mail_perms.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DeleteMailboxPermissions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/delete-mailbox-permissions.html) in *AWS CLI Command Reference*.

## delete-resource

<a name="workmail_DeleteResource_cli_topic"></a>

The following code example shows how to use delete-resource.

AWS CLI
To delete an existing resource
The following delete-resource example deletes an existing resource from Amazon WorkMail.

```
aws workmail delete-resource \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --resource-id {{r-7afe0efbade843a58cdc10251fce992c}}
```
This command produces no output.
For more information, see [Deleting a resource](https://docs.aws.amazon.com/workmail/latest/adminguide/remove_resource.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DeleteResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/delete-resource.html) in *AWS CLI Command Reference*.

## delete-user

<a name="workmail_DeleteUser_cli_topic"></a>

The following code example shows how to use delete-user.

AWS CLI
To delete a user
The following delete-user example deletes the specified user from Amazon WorkMail and all subsequent systems.

```
aws workmail delete-user \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --user-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
This command produces no output.
For more information, see [Working with users](https://docs.aws.amazon.com/workmail/latest/adminguide/users_overview.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DeleteUser](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/delete-user.html) in *AWS CLI Command Reference*.

## deregister-from-work-mail

<a name="workmail_DeregisterFromWorkMail_cli_topic"></a>

The following code example shows how to use deregister-from-work-mail.

AWS CLI
To disable an existing entity
The following deregister-from-work-mail example disables an existing entity (user, group, or resource) from using Amazon WorkMail.

```
aws workmail deregister-from-work-mail \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --entity-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}}
```
This command produces no output.
For more information, see [Disabling users](https://docs.aws.amazon.com/workmail/latest/adminguide/disable-users.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [DeregisterFromWorkMail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/deregister-from-work-mail.html) in *AWS CLI Command Reference*.
