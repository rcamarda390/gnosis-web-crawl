---
title: "Amazon WorkMail examples using AWS CLI: put-mailbox-permissions"
category: cli
audience: agent
tags: ["aws-cli"]
source_url: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md
last_reviewed: 2026-11-25
verified_against: "AWS CLI v2 user guide snapshot 2026-11-25"
task: "Use Amazon WorkMail examples using AWS CLI: put-mailbox-permissions."
relates_to:
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-8.md
  - by-subject/aws-cli/cli/aws-cli-cli-latest-userguide-cli-workmail-code-examples-10.md
---

# Amazon WorkMail examples using AWS CLI

> Source: https://docs.aws.amazon.com/cli/latest/userguide/cli_workmail_code_examples.md · Verified against: AWS CLI v2 user guide snapshot 2026-11-25 · Last reviewed: 2026-11-25 · Task: Use Amazon WorkMail examples using AWS CLI: put-mailbox-permissions.

## put-mailbox-permissions

<a name="workmail_PutMailboxPermissions_cli_topic"></a>

The following code example shows how to use put-mailbox-permissions.

AWS CLI
To set mailbox permissions
The following put-mailbox-permissions example sets full access permissions for the specified grantee (user or group). The entity represents the owner of the mailbox.

```
aws workmail put-mailbox-permissions \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --entity-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}} \
    --grantee-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}} \
    --permission-values {{FULL_ACCESS}}
```
This command produces no output.
For more information, see [Managing mailbox permissions for users](https://docs.aws.amazon.com/workmail/latest/adminguide/enable_mail_perms.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [PutMailboxPermissions](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/put-mailbox-permissions.html) in *AWS CLI Command Reference*.

## register-to-work-mail

<a name="workmail_RegisterToWorkMail_cli_topic"></a>

The following code example shows how to use register-to-work-mail.

AWS CLI
To register an existing or disabled entity
The following register-to-work-mail example enables the specified existing entity (user, group, or resource) to use Amazon WorkMail.

```
aws workmail register-to-work-mail \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --entity-id {{S-1-1-11-1122222222-2222233333-3333334444-4444}} \
    --email {{exampleGroup1@site.awsapps.com}}
```
This command produces no output.
For more information, see [Enabling groups](https://docs.aws.amazon.com/workmail/latest/adminguide/enable_existing_group.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [RegisterToWorkMail](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/register-to-work-mail.html) in *AWS CLI Command Reference*.

## reset-password

<a name="workmail_ResetPassword_cli_topic"></a>

The following code example shows how to use reset-password.

AWS CLI
To reset a user's password
The following reset-password example resets the password for the specified user.

```
aws workmail reset-password \
    --organization-id {{m-d281d0a2fd824be5b6cd3d3ce909fd27}} \
    --user-id {{S-1-1-11-1111111111-2222222222-3333333333-3333}} \
    --password {{examplePa$$w0rd}}
```
This command produces no output.
For more information, see [Resetting user password](https://docs.aws.amazon.com/workmail/latest/adminguide/reset_password.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [ResetPassword](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/reset-password.html) in *AWS CLI Command Reference*.

## tag-resource

<a name="workmail_TagResource_cli_topic"></a>

The following code example shows how to use tag-resource.

AWS CLI
To apply a tag to a resource
The following tag-resource example applies a tag with key "priority" and value "1" to the specified Amazon WorkMail organization.

```
aws workmail tag-resource \
    --resource-arn {{arn:aws:workmail:us-west-2:123456789012:organization/m-n1pq2345678r901st2u3vx45x6789yza}} \
    --tags {{"Key=priority,Value=1"}}
```
This command produces no output.
For more information, see [Tagging an Organization](https://docs.aws.amazon.com/workmail/latest/adminguide/org-tag.html) in the *Amazon WorkMail Administrator Guide*.
+  For API details, see [TagResource](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/workmail/tag-resource.html) in *AWS CLI Command Reference*.
